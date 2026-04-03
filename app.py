import streamlit as st
import numpy as np
import joblib

st.set_page_config(page_title="Sales Dashboard", layout="wide")

model = joblib.load("model.pkl")

# 🎨 Background with overlay
st.markdown("""
<style>
.stApp {
    background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
                url("https://images.unsplash.com/photo-1551288049-bebda4e38f71");
    background-size: cover;
    background-position: center;
    color: white;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    margin-bottom: 30px;
}

.box {
    background: rgba(255,255,255,0.1);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
}

.result {
    font-size: 30px;
    text-align: center;
    color: #00ffcc;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">📊 Sales Prediction Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Predict Sales based on Advertisement Budget</div>', unsafe_allow_html=True)

# Layout
col1, col2 = st.columns(2)

# Input box
with col1:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("📥 Enter Budget")

    tv = st.slider("TV Ad Budget ($)", 0, 300, 100)
    radio = st.slider("Radio Ad Budget ($)", 0, 50, 10)
    newspaper = st.slider("Newspaper Ad Budget ($)", 0, 100, 20)

    st.markdown('</div>', unsafe_allow_html=True)

# Output box
with col2:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("📈 Prediction")

    if st.button("🚀 Predict Sales"):
        input_data = np.array([[tv, radio, newspaper]])
        prediction = model.predict(input_data)

        st.markdown(f'<div class="result">Predicted Sales: {prediction[0]:.2f}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("<br><center>Made with ❤️ using Streamlit</center>", unsafe_allow_html=True)