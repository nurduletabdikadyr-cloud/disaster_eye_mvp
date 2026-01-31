import streamlit as st
from PIL import Image
import random
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Disaster Eye – Fire Detection", layout="centered")

st.title("🔥 Disaster Eye MVP")
st.markdown("AI арқылы спутник суреттерінен өрт аймақтарын анықтау")

# --- Image upload ---
uploaded_file = st.file_uploader("🛰️ Спутник суретін жүктеңіз", type=["jpg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Жүктелген спутник суреті", use_column_width=True)

    st.markdown("### 🤖 AI талдау нәтижесі:")

    # --- AI simulation ---
    fire_detected = random.choice([True, False])

    if fire_detected:
        st.error("🔥 ӨРТ АНЫҚТАЛДЫ!")

        # --- Fire coordinates (example, Kazakhstan) ---
        latitude = random.uniform(42.0, 49.0)
        longitude = random.uniform(63.0, 77.0)

        st.markdown(f"""
        **📍 Өрт координаттары:**  
        - Latitude: `{latitude:.4f}`  
        - Longitude: `{longitude:.4f}`
        """)

        # --- Map ---
        m = folium.Map(location=[latitude, longitude], zoom_start=7)

        folium.Marker(
            [latitude, longitude],
            popup="🔥 Fire Detected",
            icon=folium.Icon(color="red", icon="fire")
        ).add_to(m)

        st.markdown("### 🗺️ Өрт орналасқан аймақ")
        st_folium(m, width=700, height=500)

    else:
        st.success("🟢 Өрт анықталған жоқ")
