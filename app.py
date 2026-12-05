import streamlit as st
import streamlit.components.v1 as components
import base64
import json
from core.mystery_service import MysteryService


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)


# ==================================================
# MYSTERY SERVICE
# ==================================================

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()


# ==================================================
# CREATE CASE
# ==================================================

if "current_case" not in st.session_state:
    st.session_state.current_case = (
        st.session_state.mystery_service.create_case()
    )

case = st.session_state.current_case

case_data = (
    st.session_state.mystery_service.get_case_data(
        case.case_id
    )
)

if not case_data:
    st.error("Unable to load mystery case.")
    st.stop()

st.session_state.mystery_service.start_investigation(
    case.case_id
)


# ==================================================
# LOAD RECEPTION HALL IMAGE
# ==================================================

with open(
    "assets/f31998c2-515e-454e-a3e2-60575b5289b0.png",
    "rb"
) as image_file:

    photo_data = base64.b64encode(
        image_file.read()
    ).decode()


# ==================================================
# LOAD 3D GAME
# ==================================================

with open(
    "game.html",
    "r",
    encoding="utf-8"
) as file:

    game_code = file.read()

game_code = game_code.replace(
    "</body>",
    "<script>window.MYSTERY_CASE = "
    + json.dumps(case_data)
    + ";</script></body>"
)
import json

case_data = {
    "case_id": case.case_id,
    "title": case.title,
    "description": case.description,
    "location": case.location,
    "suspects": case.suspects,
    "evidence": case.evidence
}

game_code = game_code.replace(
    "</body>",
    f"<script>window.MYSTERY_CASE = {json.dumps(case_data)};</script></body>"
)
# ==================================================
# INSERT IMAGE
# ==================================================

game_code = game_code.replace(
    "PHOTO_DATA",
    photo_data
)


# ==================================================
# DISPLAY GAME
# ==================================================

st.title("🔍 MYSTERYVERSE")

st.caption(
    "Explore the mystery, discover clues and solve the case."
)

components.html(
    game_code,
    height=900,
    scrolling=True
)