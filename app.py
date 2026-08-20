import json
import subprocess
import tempfile
from pathlib import Path

import streamlit as st
from faster_whisper import WhisperModel
from openai import OpenAI


# =========================
# PAGE SETTINGS
# =========================

st.set_page_config(
    page_title="AI Clipping Agent",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 AI Clipping Agent")
st.caption(
    "Upload Video → AI Analysis → Best Moments → 9:16 Clips → Download"
)


# =========================
# WHISPER MODEL
# =========================

@st.cache_resource
def load_whisper():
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
    type="password"
)


# =========================
# MAIN BUTTON
# =========================

if video and st.button("🚀 AI CLIP BANAO", use_container_width=True):

    if not api_key:
        st.error("पहले OpenAI API Key डालो।")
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

        # =========================
        # AI CLIP SELECTION
        # =========================
        try:
            with st.spinner("🧠 AI best moments ढूंढ रहा है..."):
                client = OpenAI(api_key=api_key)

                prompt = f"""
You are an expert short-form video editor.

Analyze this transcript and select up to 3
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

Each clip must be between 10 and 60 seconds,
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
            # (Fixes a bug in the original filter: scaling only by width
            # left the frame shorter than 1920px for typical 16:9 source
            # video, so the crop step would fail.)
            video_filter = (
                "scale=1080:1920:force_original_aspect_ratio=increase,"
                "crop=1080:1920"
            )

            with st.spinner(f"✂️ Clip {index} बना रहा है..."):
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
                        "(देखो requirements/packages नीचे)."
                    )
                    st.stop()

            if not output_video.exists():
                continue

            made_any = True

            # =========================
            # RESULT
            # =========================
            st.divider()
            st.subheader(f"🎬 Clip {index}")
            st.video(str(output_video))
            st.write("**🔥 Hook:**", clip.get("hook", ""))
            st.write("**🎯 Title:**", clip.get("title", ""))

            hashtags = " ".join(clip.get("hashtags", []))
            st.write("**# Hashtags:**", hashtags)

            st.download_button(
                "⬇️ DOWNLOAD CLIP",
                data=output_video.read_bytes(),
                file_name=f"AI_clip_{index}.mp4",
                mime="video/mp4",
                key=f"download_{index}",
                use_container_width=True
            )

        if not made_any:
            st.error("❌ कोई clip successfully नहीं बन पाया।")


# =========================
# FOOTER
# =========================

st.divider()
st.info(
    "🛡️ Approval Mode: "
    "Agent video बनाता है लेकिन "
    "अपने-आप TikTok, Instagram या "
    "YouTube पर publish नहीं करता।"
)