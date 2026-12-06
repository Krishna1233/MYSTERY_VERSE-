import streamlit as st
import json
from pathlib import Path

st.write(
    "Frontend folder:",
    (Path(__file__).parent / "frontend").exists()
)

st.write(
    "Index HTML:",
    (Path(__file__).parent / "frontend" / "index.html").exists()
)

from mystery_component import mystery_game
from core.mystery_service import MysteryService


st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)


# ==========================================
# 1. SESSION STATE
# ==========================================

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()

service = st.session_state.mystery_service


if "current_case" not in st.session_state:
    st.session_state.current_case = service.create_case()

if "last_event_id" not in st.session_state:
    st.session_state.last_event_id = None

if "backend_result" not in st.session_state:
    st.session_state.backend_result = None


case = st.session_state.current_case
case_id = case.case_id

service.start_investigation(case_id)


# ==========================================
# 2. CONVERT DATA FOR GAME
# ==========================================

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

    if isinstance(value, (list, tuple, set)):
        return [
            make_json_safe(item)
            for item in value
        ]

    if value is None or isinstance(
        value, (str, int, float, bool)
    ):
        return value

    return str(value)


case_data = {
    "case_id": case.case_id,
    "title": case.title,
    "description": case.description,
    "location": case.location,
    "suspects": make_json_safe(case.suspects),
    "evidence": make_json_safe(case.evidence),
    "difficulty": case.difficulty
}


# ==========================================
# 3. GAME EVENT PROCESSING
# ==========================================

def process_event(event):

    if not isinstance(event, dict):
        return None

    event_id = event.get("event_id")

    if not event_id:
        return None

    if event_id == st.session_state.last_event_id:
        return None

    st.session_state.last_event_id = event_id

    event_type = event.get("type")


    # --------------------------------------
    # EVIDENCE COLLECTION
    # --------------------------------------

    if event_type == "evidence_collected":

        evidence = event.get("evidence")

        if not isinstance(evidence, str) or not evidence.strip():

            return {
                "success": False,
                "message": "Invalid evidence."
            }

        result = service.collect_evidence(
            case_id,
            evidence
        )

        return {
            "success": bool(result),
            "message": (
                "Evidence saved successfully."
                if result
                else "Evidence could not be saved."
            )
        }


    # --------------------------------------
    # SUSPECT INTERVIEW
    # --------------------------------------

    if event_type == "suspect_interview":

        suspect = event.get("suspect")

        if not isinstance(suspect, str) or not suspect.strip():

            return {
                "success": False,
                "message": "Invalid suspect."
            }

        try:

            result = service.investigation_engine.interview_suspect(
                case_id,
                suspect
            )

            return {
                "success": bool(result),
                "message": "Interview recorded."
            }

        except Exception:

            return {
                "success": False,
                "message": "Interview could not be recorded."
            }


# ==========================================
# 4. FINAL ACCUSATION
# ==========================================

    if event_type == "accusation":

        accused = event.get("suspect")

        if not isinstance(accused, str) or not accused.strip():

            return {
                "success": False,
                "message": "Invalid accusation."
            }

        progress = service.get_investigation_progress(case_id)

        collected = []

        if isinstance(progress, dict):
            collected = progress.get("collected_evidence", [])

        result = service.verify_solution(
            case_id,
            collected,
            accused_suspect=accused
        )

        return make_json_safe(result)


    return {
        "success": False,
        "message": "Unknown game event."
    }


# ==========================================
# 5. PAGE
# ==========================================

st.title("🔍 MYSTERYVERSE")

st.caption(
    "Explore the mystery. Discover clues. Solve the case."
)

st.subheader(case.title)

st.write(case.description)

st.caption(f"Location: {case.location}")

st.caption(f"Difficulty: {case.difficulty}")


# ==========================================
# 6. RUN 3D GAME
# ==========================================

event = mystery_game(
    case_data=case_data,
    backend_result=st.session_state.backend_result,
    key="mysteryverse_game"
)

st.write("3D COMPONENT CHECK")
st.write("Component response:", event)
if event:

    result = process_event(event)

    if result is not None:

        st.session_state.backend_result = result

        st.rerun()


# ==========================================
# 7. BACKEND STATUS
# ==========================================

progress = service.get_investigation_progress(case_id)

if isinstance(progress, dict):

    st.divider()

    st.subheader("Investigation Progress")

    st.json(make_json_safe(progress))


# ==========================================
# 8. CASE RESULT
# ==========================================

if st.session_state.backend_result:

    result = st.session_state.backend_result

    if result.get("success"):

        st.success(
            result.get("message", "Case completed!")
        )

        if result.get("solution"):

            st.write("### Case Solution")

            st.write(result["solution"])

    else:

        st.warning(
            result.get("message", "Keep investigating.")
        )