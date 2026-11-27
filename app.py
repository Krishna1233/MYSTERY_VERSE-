
import streamlit as st
import base64
import streamlit.components.v1 as components

with open("game.html", "r", encoding="utf-8") as file:
    game_code = file.read()

components.html(
    game_code,
    height=900,
    scrolling=False
)

st.stop()
import streamlit.components.v1 as components
from core.exploration_engine import ExplorationEngine
from core.mystery_service import MysteryService
from core.backgrounds import show_background

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)


# Initialize Engines

if "exploration_engine" not in st.session_state:
    st.session_state.exploration_engine = ExplorationEngine()

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()

if "current_case" not in st.session_state:
    st.session_state.current_case = None

if "story" not in st.session_state:
    st.session_state.story = None


# Main Game Interface

st.title("🔍 MYSTERYVERSE")
st.subheader("Enter the World of Unsolved Mysteries")

st.markdown(
    """
    Every mystery has a hidden truth.

    Discover clues, investigate evidence,
    uncover secrets and solve mysterious cases.
    """
)


# Start Investigation

if st.button("Start New Investigation"):

    try:
        case = st.session_state.mystery_service.create_case()

        st.session_state.current_case = case
        st.session_state.story = None

        st.success("New mystery case created!")

    except Exception as error:
        st.error(f"Unable to create case: {error}")


case = st.session_state.current_case


# Display Case

if case:

    st.divider()

    st.header(case.title)

    st.write("**Location:**", case.location)
    st.write("**Incident:**", case.description)

    st.subheader("Suspects")

    for suspect in case.suspects:
        st.write(f"- {suspect}")

    st.subheader("Available Evidence")

    for index, evidence in enumerate(case.evidence, start=1):
        st.write(f"{index}. {evidence}")


    # Exploration System

    st.divider()

    st.header("🕵️ Explore the Research Station")

    engine = st.session_state.exploration_engine

    location = st.selectbox(
        "Choose a Location",
        engine.get_locations()
    )
    show_background(location)


    room = engine.explore_location(location)

    if room:

        st.subheader(f"📍 {location}")

        st.write(room["description"])

        object_name = st.selectbox(
            "Inspect an Object",
            list(room["objects"].keys())
        )

        if st.button("🔍 Inspect Object"):

            clue = engine.inspect_object(
                location,
                object_name
            )

            st.info(clue)


    # Discovered Clues

    st.subheader("📁 Discovered Clues")

    clues = engine.get_discovered_clues()

    if clues:

        for index, clue in enumerate(clues, start=1):
            st.write(f"🔎 {index}. {clue}")

    else:
        st.write("No clues discovered yet.")


    # Mystery Story

    st.divider()

    if st.button("Generate Mystery Story"):

        try:
            story = st.session_state.mystery_service.generate_story(
                case.case_id
            )

            st.session_state.story = story

        except Exception as error:
            st.error(f"Unable to generate story: {error}")


    if st.session_state.get("story"):

        st.subheader("📖 Mystery Story")

        st.write(st.session_state.story["opening"])

        for item in st.session_state.story["suspect_introduction"]:
            st.write(item)

        for item in st.session_state.story["evidence_discovery"]:
            st.write(item)


# MYSTERYVERSE GAME ENGINE

import base64

with open("assets/f31998c2-515e-454e-a3e2-60575b5289b0.png", "rb") as image_file:
    photo_data = base64.b64encode(image_file.read()).decode()

with open("game.html", "r", encoding="utf-8") as file:
    game_code = file.read()

game_code = game_code.replace("PHOTO_DATA", photo_data)

components.html(game_code, height=900, scrolling=False)

st.stop()