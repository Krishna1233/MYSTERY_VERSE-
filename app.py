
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

service = st.session_state.mystery_service


# ==================================================
# CREATE CASE
# ==================================================

if "current_case" not in st.session_state:

    st.session_state.current_case = service.create_case()

case = st.session_state.current_case


# ==================================================
# GET CASE DATA
# ==================================================

case_data = service.get_case_data(case.case_id)

if not case_data:
    st.error("Unable to load mystery case.")
    st.stop()

service.start_investigation(case.case_id)


# ==================================================
# PREPARE GAME DATA
# ==================================================

def make_json_safe(value):

    if hasattr(value, "__dict__"):
        return {
            key: make_json_safe(val)
            for key, val in value.__dict__.items()
        }

    if isinstance(value, dict):
        return {
            str(key): make_json_safe(val)
            for key, val in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [make_json_safe(item) for item in value]

    if value is None or isinstance(value, (str, int, float, bool)):
        return value

    return str(value)


game_data = {
    "case_id": case.case_id,
    "title": case.title,
    "description": case.description,
    "location": case.location,
    "suspects": make_json_safe(case.suspects),
    "evidence": make_json_safe(case.evidence)
}

game_json = json.dumps(game_data, ensure_ascii=False)


# ==================================================
# LOAD RECEPTION HALL IMAGE
# ==================================================

try:

    with open(
        "assets/f31998c2-515e-454e-a3e2-60575b5289b0.png",
        "rb"
    ) as image_file:

        photo_data = base64.b64encode(
            image_file.read()
        ).decode()

except FileNotFoundError:

    photo_data = ""

    st.warning("Reception hall image not found.")


# ==================================================
# LOAD 3D GAME
# ==================================================

try:

    with open(
        "game.html",
        "r",
        encoding="utf-8"
    ) as file:

        game_code = file.read()

except FileNotFoundError:

    st.error("game.html file not found.")
    st.stop()


# ==================================================
# INJECT PYTHON CASE DATA
# ==================================================

injection = (
    "<script>"
    "window.MYSTERY_CASE = "
    + game_json
    + ";"
    "</script>"
)

game_code = game_code.replace(
    "</body>",
    injection + "</body>"
)


# ==================================================
# INSERT IMAGE DATA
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

st.caption(
    f"Current Case: {case.title}"
)

components.html(
    game_code,
    height=900,
    scrolling=True
)
