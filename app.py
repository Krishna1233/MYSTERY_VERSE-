
import streamlit as st
import streamlit.components.v1 as components
import base64
from core.mystery_service import MysteryService

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()

mystery_service = st.session_state.mystery_service

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)

# Load Reception Hall Image
with open(
    "assets/f31998c2-515e-454e-a3e2-60575b5289b0.png",
    "rb"
) as image_file:
    photo_data = base64.b64encode(
        image_file.read()
    ).decode()

# Load Game Interface
with open("game.html", "r", encoding="utf-8") as file:
    game_code = file.read()

# Insert Image
game_code = game_code.replace(
    "PHOTO_DATA",
    photo_data
)

# Display Game
components.html(
    game_code,
    height=900,
    scrolling=True
)
