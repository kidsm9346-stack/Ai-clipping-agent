import json
import subprocess
import tempfile
from pathlib import Path
import os

import streamlit as st
from faster_whisper import WhisperModel
from openai import OpenAI


# =========================
# PAGE SETTINGS
# =========================

st.set_page_config(
    page_title="AI Clipping Agent",
    page_icon="🎬",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.title("🎬 AI Clipping Agent")
st.caption(
    "Upload Video → AI Analysis → Best Moments → 9:16 Clips → Download"
)


# =========================
# SIDEBAR - SETTINGS
# =========================

with st.sidebar:
    st.header("⚙️ Settings")
    
    max_clips = st.slider(
        "Maximum clips to create:",
        min_value=1,
        max_value=5,
        value=3
    )
    
    clip_duration = st.slider(
        "Clip duration (seconds):",
        min_value=10,
        max_value=60,
        value=30
    )
    
    st.divider()
    st.info("💡 Tip: Shorter videos = faster processing")


# =========================
# WHISPER MODEL
# =========================

@st.cache_resource
def load_whisper():
    """Load Whisper model for speech-to-text"""
    return WhisperModel(
        "small",
        device="cpu",
        compute_type="int8"
    )


# =========================
# VIDEO UPLOAD
# =========================

video = st.file_uploader(
    "📱 अपना वीडियो upload करो",
    type=["mp4", "mov", "mkv", "webm"]
)


# =========================
# API KEY
# =========================

api_key = st.text_input(
    "🔐 OpenAI API Key",
    type="password",
    placeholder="sk-..."
)


# =========================
# MAIN BUTTON
# =========================

if video and st.button("🚀 AI CLIP BANAO", use_container_width=True):

    if not api_key:
        st.error("❌ पहले OpenAI API Key डालो।")
        st.stop()

    with tempfile.TemporaryDirectory() as temp_dir:
        temp_dir = Path(temp_dir)
        source_video = temp_dir / video.name
        source_video.write_bytes(video.getbuffer())

        # =========================
        # TRANSCRIPTION
        # =========================
        try:
            with st.spinner("🎧 AI video सुन रहा है..."):
                whisper = load_whisper()
                segments, info = whisper.transcribe(
                    str(source_video),
                    vad_filter=True
                )

                transcript_segments = []
                for segment in segments:
                    transcript_segments.append({
                        "start": float(segment.start),
                        "end": float(segment.end),
                        "text": segment.text.strip()
                    })
        except Exception as e:
            st.error(f"❌ Transcription फेल हो गई: {e}")
            st.stop()

        if not transcript_segments:
            st.error("❌ कोई speech नहीं मिली इस वीडियो में।")
            st.stop()

        transcript = "\n".join(
            f"[{item['start']:.1f}-{item['end']:.1f}] {item['text']}"
            for item in transcript_segments
        )

        video_duration = transcript_segments[-1]["end"]

        st.info(f"✅ Video Duration: {video_duration:.1f} seconds")

        # =========================
        # AI CLIP SELECTION
        # =========================
        try:
            with st.spinner("🧠 AI best moments ढूंढ रहा है..."):
                client = OpenAI(api_key=api_key)

                prompt = f"""
You are an expert short-form video editor.

Analyze this transcript and select up to {max_clips}
strong moments for TikTok, YouTube Shorts
and Instagram Reels.

Prioritize:

- Strong hooks
- Surprising information
- Emotional moments
- Funny moments
- Controversial moments
- Useful information
- Story payoff

Each clip must be between {clip_duration-5} and {clip_duration+20} seconds,
and start/end must fall within the transcript's
time range (0 to {video_duration:.1f} seconds).

Return ONLY valid JSON.

Format:

{{
  "clips": [
    {{
      "start": 0,
      "end": 30,
      "hook": "short hook",
      "title": "short viral title",
      "hashtags": ["#shorts", "#viral"]
    }}
  ]
}}

Transcript:

{transcript[:50000]}
"""

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    temperature=0.2,
                    response_format={"type": "json_object"},
                    messages=[{"role": "user", "content": prompt}]
                )

                result = json.loads(response.choices[0].message.content)
                clips = result.get("clips", [])
        except json.JSONDecodeError:
            st.error("❌ AI ने invalid JSON response दिया। दोबारा try करो।")
            st.stop()
        except Exception as e:
            st.error(f"❌ AI analysis फेल हो गई: {e}")
            st.stop()

        if not clips:
            st.warning("⚠️ कोई अच्छा clip नहीं मिला इस वीडियो में।")
            st.stop()

        st.success(f"🔥 {len(clips)} clips मिल गए!")

        # =========================
        # CREATE CLIPS
        # =========================
        made_any = False
        clips_data = []

        progress_bar = st.progress(0)
        progress_text = st.empty()

        for index, clip in enumerate(clips, start=1):
            try:
                start = float(clip.get("start", 0))
                end = float(clip.get("end", start + 30))
            except (TypeError, ValueError):
                st.warning(f"⚠️ Clip {index} skip किया (invalid timing).")
                continue

            # Clamp to the video's actual duration
            start = max(0.0, min(start, video_duration))
            end = max(start, min(end, video_duration))

            # Enforce max 60 seconds, min sanity check
            end = min(end, start + 60)

            if end - start < 1:
                st.warning(f"⚠️ Clip {index} skip किया (duration too short).")
                continue

            output_video = temp_dir / f"AI_clip_{index}.mp4"

            # Scale to COVER 1080x1920, then center-crop.
            video_filter = (
                "scale=1080:1920:force_original_aspect_ratio=increase,"
                "crop=1080:1920"
            )

            progress_text.text(f"✂️ Clip {index}/{len(clips)} बना रहा है...")

            try:
                subprocess.run(
                    [
                        "ffmpeg",
                        "-y",
                        "-ss", str(start),
                        "-i", str(source_video),
                        "-t", str(end - start),
                        "-vf", video_filter,
                        "-c:v", "libx264",
                        "-preset", "veryfast",
                        "-crf", "22",
                        "-c:a", "aac",
                        "-b:a", "128k",
                        str(output_video)
                    ],
                    check=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
            except subprocess.CalledProcessError as e:
                st.error(
                    f"❌ Clip {index} बनाने में ffmpeg error: "
                    f"{e.stderr.decode(errors='ignore')[:300]}"
                )
                continue
            except FileNotFoundError:
                st.error(
                    "❌ ffmpeg नहीं मिला। इसे install करो "
                    "(देखो README में)."
                )
                st.stop()

            if not output_video.exists():
                continue

            made_any = True
            clips_data.append({
                "index": index,
                "path": output_video,
                "hook": clip.get("hook", ""),
                "title": clip.get("title", ""),
                "hashtags": clip.get("hashtags", [])
            })

            progress_bar.progress((index) / len(clips))

        progress_text.empty()
        progress_bar.empty()

        if not made_any:
            st.error("❌ कोई clip successfully नहीं बन पाया।")
        else:
            # =========================
            # DISPLAY RESULTS
            # =========================
            st.divider()
            st.subheader(f"✅ {len(clips_data)} Clips Ready!")

            for clip_info in clips_data:
                st.divider()
                st.subheader(f"🎬 Clip {clip_info['index']}")
                
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.video(str(clip_info['path']))
                
                with col2:
                    st.write("**🔥 Hook:**")
                    st.caption(clip_info['hook'])
                    st.write("**🎯 Title:**")
                    st.caption(clip_info['title'])

                hashtags = " ".join(clip_info['hashtags'])
                st.write("**# Hashtags:**")
                st.code(hashtags, language="text")

                st.download_button(
                    "⬇️ DOWNLOAD CLIP",
                    data=clip_info['path'].read_bytes(),
                    file_name=f"AI_clip_{clip_info['index']}.mp4",
                    mime="video/mp4",
                    key=f"download_{clip_info['index']}",
                    use_container_width=True
                )


# =========================
# FOOTER
# =========================

st.divider()
st.info(
    "🛡️ Approval Mode: "
    "Agent video बनाता है लेकिन "
    "अपने-आप TikTok, Instagram या "
    "YouTube पर publish नहीं करता। "
    "\n\n👤 **Manual Review Required Before Posting**"
)

st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.caption("Made with ❤️")
with col2:
    st.caption("Powered by AI")
with col3:
    st.caption("v1.0")
