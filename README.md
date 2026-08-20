# 🎬 AI Clipping Agent

**Upload Video → AI Analysis → Best Moments → 9:16 Clips → Download**

एक शानदार AI-powered Streamlit app जो long-form videos से automatically viral short-form clips निकालता है!

## ✨ Features

- 📱 **Video Upload**: MP4, MOV, MKV, WEBM formats support करता है
- 🎧 **Whisper AI**: Advanced speech recognition के साथ transcription
- 🧠 **GPT-4 Analysis**: AI automatically best viral moments ढूंढता है
- ✂️ **Automatic Clips**: 9:16 vertical format में clips बनाता है (TikTok/Reels ready)
- ⬇️ **Download**: सभी clips को directly download करो
- 🛡️ **Approval Mode**: Manual approval के साथ - कोई auto-publish नहीं!

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- FFmpeg installed
- OpenAI API key

### Installation

```bash
# Clone the repository
git clone https://github.com/kidsm9346-stack/ai-clipping-agent.git
cd ai-clipping-agent

# Install Python dependencies
pip install -r requirements.txt

# Install system packages (Ubuntu/Debian)
sudo apt-get install ffmpeg

# macOS (using Homebrew)
brew install ffmpeg

# Windows (using Chocolatey)
choco install ffmpeg
```

### Run Locally

```bash
streamlit run app.py
```

फिर अपने browser में `http://localhost:8501` खोलें।

## 📋 How to Use

1. **Video Upload करो**: 📱 button से अपना video चुनो
2. **OpenAI API Key दो**: 🔐 अपनी key paste करो
3. **🚀 AI CLIP BANAO दबाओ**: AI automatically:
   - Video को transcribe करेगा
   - Best moments ढूंढेगा
   - 9:16 clips बनाएगा
4. **Download करो**: सभी clips को download करने का option

## ⚙️ Configuration

### Whisper Model
- Current: `small` (CPU optimized)
- Options: `tiny`, `base`, `small`, `medium`, `large`

### OpenAI Model
- Current: `gpt-4o-mini` (cost-effective)
- Options: `gpt-4`, `gpt-4o`, `gpt-3.5-turbo`

### Video Settings
- Output Format: MP4 (H.264)
- Resolution: 1080x1920 (9:16 aspect ratio)
- Codec: libx264 (veryfast preset)
- Audio: AAC 128kbps

## 🔧 Project Structure

```
ai-clipping-agent/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── packages.txt        # System packages (FFmpeg)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 📊 How It Works

```
┌─────────────────────────┐
│   Video Upload          │
└────────────┬────────────┘
             │
             ▼
┌──────────────────────────────────────────┐
│   Whisper Transcribe   │ (Speech to Text)
└────────────┬───────────────────────────────┘
             │
             ▼
┌───────────────────────────────────────────────┐
│   GPT-4 Analysis        │ (Find Best Moments)
└────────────┬────────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│   FFmpeg Processing    │ (Create 9:16 Clips)
└────────────┬─────────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│   Download Ready!                              │
└──────────────────────────────────────────────┘
```

## 💰 Cost Estimation

- **Whisper API**: ~$0.02 per 60 minutes of audio
- **GPT-4o-mini**: ~$0.15 per 1M input tokens
- **Average video** (10 min): ~$0.10-$0.30 total

## 🚀 Deploy to Streamlit Cloud

1. Push to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Click "New app"
4. Select this repository
5. Set secrets:
   ```
   OPENAI_API_KEY=your_key_here
   ```

## 🐛 Troubleshooting

### FFmpeg not found
```bash
# Make sure FFmpeg is installed
ffmpeg -version
```

### Whisper transcription fails
- Check audio quality
- Ensure sufficient system RAM (2GB+)
- Try smaller audio files first

### OpenAI API errors
- Verify API key is correct
- Check account has credits
- Monitor rate limits

## 📝 License

MIT License - feel free to use in your projects!

## 👨‍💻 Contributing

Issues और pull requests welcome! 🎉

## 💬 Support

कोई सवाल? Issues tab में open करो या discussions में comment दो!

---

**Made with ❤️ for content creators**