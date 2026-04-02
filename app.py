import streamlit as st
import datetime
import random

st.set_page_config(page_title="IoT Smart Mirror", layout="wide", page_icon="🪞")

st.markdown("""
<style>
    .block-container { padding-top: 1rem; }
    .metric-label { font-size: 12px; color: #888; }
    .big-clock { font-size: 48px; font-weight: 300; letter-spacing: 2px; }
</style>
""", unsafe_allow_html=True)

# ─── SIDEBAR ────────────────────────────────────────────────────────────────
st.sidebar.title("🪞 Smart Mirror")
st.sidebar.caption("IoT + ML Dashboard")
module = st.sidebar.radio("Navigate", [
    "Dashboard", "Weather", "Emotion AI", "Health ML", "News", "Music Mood"
])

st.sidebar.divider()
st.sidebar.markdown("**Model Status**")
st.sidebar.success("Emotion model ready")
st.sidebar.success("Health classifier ready")
st.sidebar.warning("News API (add key)")
st.sidebar.success("Weather API connected")

# ─── HEADER ─────────────────────────────────────────────────────────────────
now = datetime.datetime.now()
col_title, col_clock = st.columns([3, 1])
with col_title:
    st.title("IoT Smart Mirror")
with col_clock:
    st.markdown(f"<div class='big-clock'>{now.strftime('%H:%M')}</div>", unsafe_allow_html=True)
    st.caption(now.strftime("%A, %B %d %Y"))

st.divider()

# ════════════════════════════════════════════════════════════════════════════
# MODULE: DASHBOARD (Home)
# ════════════════════════════════════════════════════════════════════════════
if module == "Dashboard":
    st.subheader("Overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Heart Rate", "72 bpm", "+2")
    c2.metric("Steps Today", "4,210", "-5,790 to goal")
    c3.metric("Sleep", "7.2 hrs", "+0.3")
    c4.metric("Calories", "1,840 kcal", "-160 to goal")

    st.divider()
    col_w, col_e = st.columns(2)
    with col_w:
        st.markdown("### 🌤 Weather Snapshot")
        st.markdown("**Hyderabad** — 34°C, Partly Cloudy")
        st.markdown("Humidity: 58% | Wind: 14 km/h")
        st.info("Recommendation: Wear light clothes, carry water")

    with col_e:
        st.markdown("### 😊 Last Emotion Detected")
        st.success("Happy (72% confidence)")
        st.progress(0.72, text="Happy")
        st.progress(0.18, text="Neutral")
        st.progress(0.10, text="Sad")

# ════════════════════════════════════════════════════════════════════════════
# MODULE: WEATHER
# ════════════════════════════════════════════════════════════════════════════
elif module == "Weather":
    from utils import get_weather
    st.subheader("🌦 Live Weather")
    city = st.text_input("Enter City", value="Hyderabad")
    if st.button("Get Weather"):
        data = get_weather(city)
        if data:
            col1, col2, col3 = st.columns(3)
            col1.metric("Temperature", f"{data['temp']}°C")
            col2.metric("Humidity", f"{data['humidity']}%")
            col3.metric("Wind Speed", f"{data['wind']} km/h")
            st.info(f"Condition: {data['condition']}")
            st.success(data['tip'])
        else:
            st.warning("Could not fetch weather. Check your API key in utils.py")

# ════════════════════════════════════════════════════════════════════════════
# MODULE: EMOTION AI
# ════════════════════════════════════════════════════════════════════════════
elif module == "Emotion AI":
    from emotion_model import detect_emotion
    st.subheader("😊 Face Emotion Detection")
    st.caption("Upload a photo — the ML model detects your emotion.")

    uploaded = st.file_uploader("Upload face image", type=["jpg", "jpeg", "png"])
    if uploaded:
        st.image(uploaded, caption="Uploaded Image", width=300)
        with st.spinner("Analysing emotion..."):
            result = detect_emotion(uploaded)
        st.success(f"Detected Emotion: **{result['emotion']}**")
        st.markdown("#### Confidence Scores")
        for emo, score in result["scores"].items():
            st.progress(score / 100, text=f"{emo}: {score}%")

# ════════════════════════════════════════════════════════════════════════════
# MODULE: HEALTH ML
# ════════════════════════════════════════════════════════════════════════════
elif module == "Health ML":
    from health_model import predict_health
    st.subheader("🏃 Health Risk Predictor")
    st.caption("Enter your daily stats — ML model predicts your health status.")

    col1, col2, col3 = st.columns(3)
    steps = col1.number_input("Steps today", 0, 30000, 5000, step=500)
    heart_rate = col2.number_input("Heart Rate (bpm)", 40, 200, 75)
    sleep = col3.number_input("Sleep hours", 0.0, 12.0, 7.0, step=0.5)

    bmi = st.slider("BMI", 10.0, 50.0, 22.5, step=0.1)

    if st.button("Predict Health Status"):
        result = predict_health(steps, heart_rate, sleep, bmi)
        if result["status"] == "Healthy":
            st.success(f"✅ Status: {result['status']} (Confidence: {result['confidence']}%)")
        else:
            st.error(f"⚠️ Status: {result['status']} (Confidence: {result['confidence']}%)")
        st.info(result["tip"])

# ════════════════════════════════════════════════════════════════════════════
# MODULE: NEWS
# ════════════════════════════════════════════════════════════════════════════
elif module == "News":
    from utils import get_news
    st.subheader("📰 Top News Headlines")
    category = st.selectbox("Category", ["technology", "health", "science", "sports", "business"])
    if st.button("Fetch News"):
        articles = get_news(category)
        if articles:
            for i, a in enumerate(articles[:5], 1):
                with st.expander(f"{i}. {a['title']}"):
                    st.write(a.get("description", "No description available."))
                    if a.get("url"):
                        st.markdown(f"[Read more →]({a['url']})")
        else:
            st.warning("Could not fetch news. Add your NewsAPI key in utils.py")

# ════════════════════════════════════════════════════════════════════════════
# MODULE: MUSIC MOOD
# ════════════════════════════════════════════════════════════════════════════
elif module == "Music Mood":
    st.subheader("🎵 Mood-Based Music Suggester")
    emotion = st.selectbox("Select your current mood", [
        "Happy", "Sad", "Angry", "Neutral", "Fearful", "Surprised", "Disgusted"
    ])

    mood_map = {
        "Happy":     ["Pop", "Indie Dance", "Upbeat Jazz", "Feel-good R&B"],
        "Sad":       ["Acoustic", "Classical", "Soft Piano", "Ambient"],
        "Angry":     ["Heavy Metal", "Punk Rock", "Drum & Bass", "Hip-Hop"],
        "Neutral":   ["Lo-fi Beats", "Chillhop", "Jazz", "Ambient Electronic"],
        "Fearful":   ["Calming Meditation", "Nature Sounds", "Soft Classical"],
        "Surprised": ["Upbeat Pop", "Electronic", "Dance"],
        "Disgusted": ["Calming Jazz", "Instrumental", "Acoustic"],
    }

    genres = mood_map.get(emotion, ["Lo-fi Beats"])
    st.success(f"Mood detected: **{emotion}**")
    st.markdown("#### Recommended Genres")
    cols = st.columns(len(genres))
    for col, genre in zip(cols, genres):
        col.info(genre)

    st.divider()
    st.markdown("#### Sample Playlist Prompt")
    st.code(f'Search Spotify: "{genres[0]} playlist for {emotion} mood"')
