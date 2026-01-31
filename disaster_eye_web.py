import streamlit as st
from PIL import Image
import random

st.set_page_config(page_title="Disaster Eye MVP", layout="centered")
st.title("🌍 Disaster Eye MVP")

st.markdown("Upload a satellite image and simulate disaster detection using AI.")

uploaded_file = st.file_uploader("Upload Satellite Image", type=["jpg","png"])
if uploaded_file:
    img = Image.open(uploaded_file)
    st.image(img, caption='Uploaded Image', use_column_width=True)

    # AI симуляциясы
    pred = random.choice(["Fire", "No Fire"])
    if pred == "Fire":
        st.warning("🔥 Fire detected!")
    else:
        st.success("🟢 No fire detected")
