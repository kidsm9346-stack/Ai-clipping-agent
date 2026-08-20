# 😂 Random Joke Generator

**Get Random Jokes from Internet - बेहतरीन jokes के लिए तैयार रहो!**

यह एक Streamlit app है जो **JokeAPI** का use करके random jokes generate करता है। विभिन्न categories, safe mode, और history feature के साथ!

## ✨ Features

- 🎲 **Random Jokes**: किसी भी category से random joke पाओ
- 🎭 **Multiple Categories**: General, Programming, Knock-Knock jokes
- 🛡️ **Safe Mode**: Family-friendly jokes के लिए toggle करो
- 💾 **Save Jokes**: Favorites को save करके रख सकते हो
- 📚 **History**: Session में saved jokes का history देखो
- 📋 **JSON View**: Raw API response को देख सकते हो
- 🔧 **Easy Settings**: Sidebar से configuration करो

## 🚀 Quick Start

### Installation

```bash
# Clone या navigate करो
cd ai-clipping-agent

# Install dependencies
pip install -r joke_requirements.txt
```

### Run Local

```bash
streamlit run joke_generator.py
```

फिर `http://localhost:8501` पर खुलेगा।

## 📖 How to Use

1. **Joke Type चुनो** (Sidebar में):
   - `Any` - कोई भी joke
   - `General` - आम jokes
   - `Programming` - Programmer jokes
   - `Knock-Knock` - Knock-knock jokes

2. **Safe Mode**:
   - ✅ Enable करो family-friendly content के लिए
   - ⚠️ Disable करो सभी jokes के लिए

3. **🎲 Get Random Joke** दबाओ

4. **Joke देखो**:
   - Single-part jokes (एक line)
   - Two-part jokes (Setup + Delivery)

5. **Save करो** (Optional):
   - 💾 Save button से favorites में add करो
   - 📚 History में देख सकते हो

## 🔧 API Configuration

### JokeAPI Endpoints

```bash
# Any joke
https://v2.jokeapi.dev/joke/Any

# Specific category
https://v2.jokeapi.dev/joke/General
https://v2.jokeapi.dev/joke/Programming
https://v2.jokeapi.dev/joke/Knock-Knock

# Safe mode
https://v2.jokeapi.dev/joke/Any?safe-mode
```

### Response Structure

**Single-part joke:**
```json
{
  "error": false,
  "category": "General",
  "type": "single",
  "joke": "Why did the scarecrow win an award? Because he was outstanding in his field!",
  "flags": {
    "nsfw": false,
    "religious": false,
    "political": false,
    "racist": false,
    "sexist": false,
    "explicit": false
  },
  "id": 123,
  "safe": true,
  "lang": "en"
}
```

**Two-part joke:**
```json
{
  "error": false,
  "category": "Programming",
  "type": "twopart",
  "setup": "How many programmers does it take to change a light bulb?",
  "delivery": "None, that's a hardware problem!",
  "flags": {...},
  "id": 456,
  "safe": true,
  "lang": "en"
}
```

## 📊 Session State Management

App यह track करता है:
- Current joke
- Joke history
- Settings (joke type, safe mode)
- Loading state

## 🎯 Available Categories

- **General**: सामान्य jokes
- **Programming**: Coder jokes
- **Knock-Knock**: Classic knock-knock jokes
- **Any**: सभी categories mix

## ⚙️ Customization

### अपना API configure करो

```python
# joke_generator.py में edit करो:
base_url = "https://v2.jokeapi.dev/joke"

# Different endpoint use करो:
endpoint = f"{base_url}/Programming"
```

### Safe Mode Parameters

```python
# Safe mode enable (default)
endpoint += "?safe-mode"

# Safe mode disable
endpoint += "?safe-mode=false"

# Additional filters
endpoint += "?type=single"  # केवल single jokes
endpoint += "?type=twopart" # केवल two-part jokes
```

## 🐛 Troubleshooting

### API not responding
```bash
# Check internet connection
python -c "import requests; print(requests.get('https://v2.jokeapi.dev/joke/Any').json())"
```

### No jokes showing
- Safe mode को toggle करके try करो
- Different category चुनो
- Browser cache clear करो

### Streamlit error
```bash
# Requirements reinstall करो
pip install --upgrade streamlit requests
```

## 📚 Dependencies

- **streamlit** >= 1.32 - Web UI framework
- **requests** >= 2.31.0 - HTTP library for API calls

## 🌐 External APIs Used

- **JokeAPI** (https://jokeapi.dev)
  - Free tier: ✅ Unlimited requests
  - Rate limit: No strict limit for public use
  - Response time: ~500-1000ms

## 🔐 Security Notes

- ✅ No API key required (public API)
- ✅ No user data stored on server
- ✅ Session data only (local to your browser)
- ✅ HTTPS connection

## 🎨 UI Components

- **Header**: Title और caption
- **Sidebar**: Settings panel
- **Main Area**: Joke display
- **Expander**: History section
- **Metrics**: Joke metadata
- **Footer**: Info और tips

## 💡 Tips & Tricks

1. **Batch jokes**: Multiple times click करके different jokes try करो
2. **Category-specific**: Programming jokes के लिए Programming category use करो
3. **Share jokes**: JSON view से copy करके share कर सकते हो
4. **Safe browsing**: Safe mode को enable रख सकते हो

## 🚀 Deployment

### Streamlit Cloud पर deploy करो

1. GitHub पर push करो
2. https://streamlit.io/cloud जाओ
3. "New app" click करो
4. Repository select करो
5. File path: `joke_generator.py`
6. Deploy! 🎉

## 📝 License

MIT License - अपने projects में freely use कर सकते हो!

## 🤝 Contributing

Ideas या improvements? GitHub में issue या PR create करो!

## 📞 Support

- **JokeAPI Docs**: https://jokeapi.dev
- **Streamlit Docs**: https://docs.streamlit.io
- **GitHub Issues**: इस repository में issues open करो

---

**Made with ❤️ for joke lovers** 😂
