import streamlit as st
from src.predict import predict_fake_news
import base64

# --- Encode image to base64 ---
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# --- Get image in base64 ---
bg_image = get_base64_image("news.jpeg")  # ✅ Make sure image is in same folder

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# --- CUSTOM CSS ---
st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpeg;base64,{bg_image}");
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
    }}
    .main {{
        background: rgba(255, 255, 255, 0.85);
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        max-width: 700px;
        margin: 2rem auto;
    }}
    h1 {{
        color: #1f2937;
        text-align: center;
        font-size: 2.8rem;
    }}
    .footer {{
        text-align: center;
        margin-top: 2rem;
        font-size: 0.85rem;
        color: #6b7280;
    }}
    .result-box {{
        padding: 1rem;
        border-radius: 10px;
        font-size: 1.5rem;
        font-weight: bold;
        text-align: center;
        color: white;
        margin-top: 1.5rem;
    }}
    .real {{
        background-color: #10b981;
    }}
    .fake {{
        background-color: #ef4444;
    }}
    textarea {{
        font-size: 1rem !important;
    }}
    </style>
""", unsafe_allow_html=True)

# --- TITLE ---
st.markdown('<div class="main">', unsafe_allow_html=True)
st.markdown("<h1>🧠 Fake News Detector</h1>", unsafe_allow_html=True)
st.markdown("### Powered by AI | Detect whether the news article is Real or Fake.")

# --- INPUT ---
input_text = st.text_area("📝 Enter News Article Text Below:", height=200, help="Paste a news article or text snippet.")

# --- PREDICT ---
if st.button("🔍 Analyze"):
    if input_text.strip() == "":
        st.warning("Please enter some text before analyzing.")
    else:
        result = predict_fake_news(input_text)
        color_class = "real" if result == "Real" else "fake"
        st.markdown(f'<div class="result-box {color_class}">🧾 This news is <strong>{result.upper()}</strong>.</div>', unsafe_allow_html=True)

# --- FOOTER ---
st.markdown('<div class="footer">Made with ❤️ by an AIML Full Stack Developer</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)


