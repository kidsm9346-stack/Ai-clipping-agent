import streamlit as st
import requests
import json
from datetime import datetime

# =========================
# PAGE SETTINGS
# =========================

st.set_page_config(
    page_title="Random Joke Generator",
    page_icon="😂",
    layout="centered"
)

st.title("😂 Random Joke Generator")
st.caption("Get random jokes from the internet - बेहतरीन jokes के लिए तैयार रहो!")

# =========================
# SIDEBAR - CONFIGURATION
# =========================

with st.sidebar:
    st.header("⚙️ Settings")
    joke_type = st.selectbox(
        "Joke Type चुनो:",
        [
            "Any",
            "General",
            "Programming",
            "Knock-Knock"
        ]
    )
    
    safe_mode = st.checkbox(
        "🛡️ Safe Mode (Family-friendly)",
        value=True
    )
    
    st.divider()
    st.info(
        "💡 यह app **JokeAPI** का use करता है।\n"
        "API: https://jokeapi.dev"
    )

# =========================
# MAIN CONTENT
# =========================

col1, col2 = st.columns(2)

with col1:
    if st.button("🎲 Get Random Joke", use_container_width=True):
        st.session_state.show_joke = True
        st.session_state.loading = True

with col2:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state.show_joke = False
        st.session_state.joke_data = None

# Initialize session state
if "show_joke" not in st.session_state:
    st.session_state.show_joke = False
if "joke_data" not in st.session_state:
    st.session_state.joke_data = None
if "loading" not in st.session_state:
    st.session_state.loading = False

# =========================
# FETCH JOKE FROM API
# =========================

if st.session_state.show_joke and st.session_state.loading:
    with st.spinner("🔄 Joke ढूंढ रहे हैं..."):
        try:
            # Build API URL based on selections
            base_url = "https://v2.jokeapi.dev/joke"
            
            if joke_type == "Any":
                endpoint = f"{base_url}/Any"
            elif joke_type == "General":
                endpoint = f"{base_url}/General"
            elif joke_type == "Programming":
                endpoint = f"{base_url}/Programming"
            elif joke_type == "Knock-Knock":
                endpoint = f"{base_url}/Knock-Knock"
            
            # Add safe mode parameter
            if safe_mode:
                endpoint += "?safe-mode"
            else:
                endpoint += "?safe-mode=false"
            
            # Fetch joke
            response = requests.get(endpoint, timeout=10)
            response.raise_for_status()
            
            st.session_state.joke_data = response.json()
            st.session_state.loading = False
            st.rerun()
            
        except requests.exceptions.Timeout:
            st.error("❌ API timeout - फिर से try करो")
            st.session_state.loading = False
        except requests.exceptions.ConnectionError:
            st.error("❌ Internet connection error")
            st.session_state.loading = False
        except requests.exceptions.HTTPError as e:
            st.error(f"❌ API Error: {e}")
            st.session_state.loading = False
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.session_state.loading = False

# =========================
# DISPLAY JOKE
# =========================

if st.session_state.show_joke and st.session_state.joke_data:
    joke = st.session_state.joke_data
    
    st.divider()
    
    # Check if joke is single-part or two-part
    if joke.get("type") == "single":
        st.success("✅ Joke मिल गया!")
        st.markdown(f"## 🎭 {joke.get('joke')}")
        
    elif joke.get("type") == "twopart":
        st.success("✅ Joke मिल गया!")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📌 Setup:")
            st.info(joke.get('setup'))
        
        with col2:
            st.markdown("### 😂 Delivery:")
            st.success(joke.get('delivery'))
    
    st.divider()
    
    # Display metadata
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Type", joke.get('category', 'N/A'))
    
    with col2:
        st.metric("Format", joke.get('type', 'N/A').title())
    
    with col3:
        safe_status = "✅ Safe" if joke.get('safe', False) else "⚠️ Not Safe"
        st.metric("Safe Mode", safe_status)
    
    with col4:
        st.metric("ID", joke.get('id', 'N/A'))
    
    # JSON view toggle
    if st.checkbox("📋 Show Raw JSON"):
        st.json(joke)

# =========================
# HISTORY (Session-based)
# =========================

if "joke_history" not in st.session_state:
    st.session_state.joke_history = []

if st.session_state.show_joke and st.session_state.joke_data:
    if st.button("💾 Save this joke", use_container_width=True):
        joke_entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "joke": st.session_state.joke_data
        }
        st.session_state.joke_history.append(joke_entry)
        st.success("✅ Joke saved!")

if st.session_state.joke_history:
    with st.expander(f"📚 History ({len(st.session_state.joke_history)} jokes)"):
        for i, entry in enumerate(st.session_state.joke_history, 1):
            st.write(f"**{i}. {entry['timestamp']}**")
            joke_data = entry['joke']
            if joke_data.get('type') == 'single':
                st.write(f"> {joke_data.get('joke')}")
            else:
                st.write(f"> {joke_data.get('setup')}")
                st.write(f"> **{joke_data.get('delivery')}**")
            st.divider()

# =========================
# FOOTER
# =========================

st.divider()
st.markdown("""
### 🎯 Features:
- 🎲 Random joke generator
- 🔧 Different joke categories
- 🛡️ Safe mode toggle
- 💾 Save favorite jokes
- 📊 Joke history
- 📋 Raw JSON view

### 🔗 API Source:
- **JokeAPI**: https://jokeapi.dev
- Categories: General, Programming, Knock-Knock, और ज्यादा!

### 💡 Tips:
- Different categories try करो
- Safe mode को toggle करो
- Jokes को save करके रख सकते हो
""")
