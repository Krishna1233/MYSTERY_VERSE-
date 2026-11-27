
import streamlit as st

from core.mystery_service import MysteryService


st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 MYSTERYVERSE")
st.subheader("Enter the World of Unsolved Mysteries")

st.markdown(
    """
    Every mystery has a hidden truth.

    Discover clues, investigate evidence,
    uncover secrets and solve mysterious cases.
    """
)

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()

if "current_case" not in st.session_state:
    st.session_state.current_case = None

if "story" not in st.session_state:
    st.session_state.story = None

if st.button("Start New Investigation"):
    try:
        case = st.session_state.mystery_service.create_case()

        st.session_state.current_case = case
        st.session_state.story = None

        st.success("New mystery case created!")

    except Exception as error:
        st.error(f"Unable to create case: {error}")

case = st.session_state.current_case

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

    if st.button("Generate Mystery Story"):
        try:
            story = st.session_state.mystery_service.generate_story(
                case.case_id
            )
            st.session_state.story = story

        except Exception as error:
            st.error(f"Unable to generate story: {error}")

    if st.session_state.get("story"):
        st.subheader("Mystery Story")
        st.write(st.session_state.story["opening"])

        for item in st.session_state.story["suspect_introduction"]:
            st.write(item)

        for item in st.session_state.story["evidence_discovery"]:
            st.write(item)
