# 🎬 AI Clipping Agent

एक powerful Streamlit app जो automatically video से best moments को AI से ढूंढता है और 9:16 clips बनाता है!

## ✨ Features

✅ **Video Upload** - MP4, MOV, MKV, WebM support
✅ **AI Speech Recognition** - Faster Whisper से automatic transcription
✅ **Smart Clip Selection** - GPT-4 से viral moments identify करता है
✅ **9:16 Format** - Instagram Reels, TikTok, YouTube Shorts के लिए perfect
✅ **Customizable Settings** - Clip duration और count adjust कर सकते हो
✅ **One-Click Download** - सभी clips आसानी से download करो

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install FFmpeg

**Mac:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt-get install ffmpeg
```

**Windows:**
```bash
choco install ffmpeg
```

### Step 3: Run the App

```bash
streamlit run app.py
```

App browser में खुल जाएगा: `http://localhost:8501`

## 📋 How to Use

1. 📱 **Video Upload करो** - अपना video file select करो
2. 🔐 **API Key डालो** - OpenAI API key paste करो
3. ⚙️ **Settings Adjust करो** (Optional):
   - Maximum clips (1-5)
   - Clip duration (10-60 seconds)
4. 🚀 **"AI CLIP BANAO" दबाओ** - Processing start होगी
5. ⬇️ **Clips Download करो** - तैयार videos download करो

## 🔑 API Keys कहां से लें?

### OpenAI API Key
1. [platform.openai.com](https://platform.openai.com) पर जाओ
2. Login करो (या signup करो)
3. **API Keys** section में जाओ
4. **Create new secret key** दबाओ
5. Key copy करो और app में paste करो

## 📊 How It Works

```
Video Upload
    ↓
Whisper Transcription (Speech → Text)
    ↓
GPT-4 Analysis (Best Moments Find करो)
    ↓
FFmpeg Processing (9:16 Format में convert करो)
    ↓
Download Ready Clips
```

## ⚙️ Configuration

### Default Settings:
- **Max Clips:** 3
- **Clip Duration:** 30 seconds
- **Video Format:** 1080x1920 (9:16)
- **Video Codec:** H.264
- **Audio Codec:** AAC 128k

## 🛡️ Security

✅ API keys are NOT stored anywhere
✅ Videos are processed locally
✅ Temporary files are auto-deleted
✅ Manual approval before posting (Approval Mode)

## 📦 Project Structure

```
ai-clipping-agent/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── packages.txt        # System dependencies
└── README.md          # This file
```

## 🔧 Troubleshooting

### FFmpeg नहीं मिल रहा?
```bash
# Check if FFmpeg is installed
ffmpeg -version

# If not, install it
# Mac: brew install ffmpeg
# Ubuntu: sudo apt-get install ffmpeg
# Windows: choco install ffmpeg
```

### API Key Error?
- Verify कि आपका API key सही है
- Check करो कि आपके पास sufficient credits हैं
- OpenAI console में जाकर key को regenerate करो

### Video Upload नहीं हो रहा?
- File size check करो (बहुत बड़ा न हो)
- Format check करो (MP4, MOV, MKV, WebM)
- Browser refresh करो

### Transcription Fail?
- Video में कोई speech होनी चाहिए
- Audio quality अच्छी होनी चाहिए
- Try करो छोटा video

## 💡 Tips for Better Clips

✅ Clear audio वाला video use करो
✅ Engaging content का selection करो
✅ Catchy hooks वाले moments चुनो
✅ Vertical format के लिए optimized करो
✅ Proper lighting और framing रखो

## 📈 Production Deployment

### Streamlit Cloud पर Deploy करो:

1. GitHub पर repository push करो
2. [streamlit.io](https://streamlit.io) पर जाओ
3. **New app** दबाओ
4. अपना repo select करो
5. **app.py** select करो
6. **Advanced settings** में environment variables add करो

## 🤝 Contributing

Improvements या bug fixes के लिए:
1. Fork करो
2. Feature branch बनाओ
3. Changes commit करो
4. Pull request करो

## 📝 License

MIT License - freely use और modify कर सकते हो

## 🆘 Support

Issues या questions के लिए GitHub issues open करो।

---

## 🎯 Roadmap

- [ ] Auto-posting to TikTok/Instagram
- [ ] Batch processing (multiple videos)
- [ ] Custom watermarks
- [ ] Music integration
- [ ] Multi-language support
- [ ] Advanced filtering options
- [ ] Analytics dashboard

---

**Made with ❤️ by AI Clipping Agent Team**

*Powered by Faster Whisper + GPT-4 + FFmpeg*
