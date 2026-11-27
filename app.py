
import streamlit as st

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

if "current_room" not in st.session_state:
    st.session_state.current_room = "Reception Hall"

if "collected_clues" not in st.session_state:
    st.session_state.collected_clues = []

room = st.session_state.current_room

st.markdown("""
<style>
.game-screen {
    background: linear-gradient(135deg, #080e1c, #17243b);
    border: 1px solid #52647c;
    border-radius: 15px;
    padding: 20px;
    color: white;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="game-screen">', unsafe_allow_html=True)
st.title("🎮 MYSTERYVERSE")
st.subheader("THE MISSING ARTIFACT")
st.write("🕯️ Explore • Investigate • Discover")
st.markdown("</div>", unsafe_allow_html=True)

st.markdown(f"### 📍 Current Location: {room}")

if room == "Reception Hall":
    st.image(
        "assets/f31998c2-515e-454e-a3e2-60575b5289b0.png",
        use_container_width=True
    )
    st.write("A mysterious reception hall. Something is hidden here.")

elif room == "Corridor":
    st.write("🌑 A dark corridor. You hear strange footsteps.")

elif room == "Library":
    st.write("📚 An old library. Dusty books hide a secret.")

elif room == "Study Room":
    st.write("🗝️ A private study room. Someone left evidence behind.")

st.divider()

st.subheader("🕹️ MOVE / EXPLORE")

col1, col2 = st.columns(2)

with col1:
    if st.button("🏛️ Reception Hall", key="room_hall", use_container_width=True):
        st.session_state.current_room = "Reception Hall"
        st.rerun()

    if st.button("🌑 Dark Corridor", key="room_corridor", use_container_width=True):
        st.session_state.current_room = "Corridor"
        st.rerun()

with col2:
    if st.button("📚 Old Library", key="room_library", use_container_width=True):
        st.session_state.current_room = "Library"
        st.rerun()

    if st.button("🗝️ Study Room", key="room_study", use_container_width=True):
        st.session_state.current_room = "Study Room"
        st.rerun()

st.divider()

st.subheader("🔍 INVESTIGATION")

clues = {
    "Reception Hall": "A mysterious torn invitation",
    "Corridor": "Strange muddy footprints",
    "Library": "An old hidden letter",
    "Study Room": "A broken golden key"
}

if st.button("🕵️ Investigate This Room", use_container_width=True):
    clue = clues[room]

    if clue not in st.session_state.collected_clues:
        st.session_state.collected_clues.append(clue)
        st.success("🔎 CLUE DISCOVERED: " + clue)
    else:
        st.info("You have already discovered this clue.")

st.divider()

st.subheader("🎒 YOUR EVIDENCE INVENTORY")

if st.session_state.collected_clues:
    for clue in st.session_state.collected_clues:
        st.write("🔐 " + clue)
else:
    st.write("No clues collected yet. Start investigating!")

st.caption("Every clue brings you closer to the hidden truth.")
