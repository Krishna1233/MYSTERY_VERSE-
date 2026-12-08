
# ============================================================
# MYSTERYVERSE - ADVANCED HYBRID MYSTERY GAME
# Complete Streamlit Application
# 10 Selectable Mystery Levels
# ============================================================

import streamlit as st
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone

from mystery_component import mystery_game
from core.mystery_service import MysteryService
from core.mystery_data import (
    MYSTERY_BLUEPRINTS,
    get_blueprint_by_type
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# APPLICATION STYLE
# ============================================================

st.markdown("""
<style>
    .stApp {
        background: #080d18;
        color: #edf2ff;
    }

    h1, h2, h3 {
        color: #e8c879 !important;
    }

    .mv-header {
        text-align: center;
        padding: 18px 8px;
        border: 1px solid #55472d;
        border-radius: 14px;
        background: linear-gradient(135deg,#101b30,#171321);
        margin-bottom: 18px;
    }

    .mv-subtitle {
        color: #aab8ce;
        text-align: center;
        letter-spacing: 2px;
        font-size: 12px;
    }

    .mv-panel {
        padding: 14px;
        border: 1px solid #34445d;
        border-radius: 12px;
        background: #111b2b;
        margin: 8px 0;
    }

    div.stButton > button {
        border-radius: 9px;
        min-height: 42px;
        font-weight: 700;
    }

    [data-testid="stMetric"] {
        background: #111b2b;
        padding: 12px;
        border: 1px solid #34445d;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="mv-header">
    <h1>🕵️ MYSTERYVERSE</h1>
    <div class="mv-subtitle">
        ADVANCED HYBRID MYSTERY INVESTIGATION GAME
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# JSON SAFETY
# ============================================================

def make_json_safe(value):

    if isinstance(value, dict):
        return {
            str(key): make_json_safe(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple, set)):
        return [
            make_json_safe(item)
            for item in value
        ]

    if hasattr(value, "isoformat"):
        return value.isoformat()

    if value is None or isinstance(
        value, (str, int, float, bool)
    ):
        return value

    return str(value)


# ============================================================
# SESSION STATE
# ============================================================

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()

if "current_case" not in st.session_state:
    st.session_state.current_case = None

if "last_event_id" not in st.session_state:
    st.session_state.last_event_id = None

if "backend_result" not in st.session_state:
    st.session_state.backend_result = None

if "selected_level" not in st.session_state:
    st.session_state.selected_level = None

if "level_started" not in st.session_state:
    st.session_state.level_started = False

if "processed_events" not in st.session_state:
    st.session_state.processed_events = []


service = st.session_state.mystery_service


# ============================================================
# TEN MYSTERY LEVELS
# ============================================================

LEVELS = [
    "The Missing Artifact",
    "The Locked Room",
    "The Midnight Train",
    "The Hidden Laboratory",
    "The Mountain Disappearance",
    "The Silent Library",
    "The Corporate Secret",
    "The Deserted Lighthouse",
    "The Forgotten Photograph",
    "The Vanishing Painting"
]


LEVEL_DESCRIPTIONS = {
    "The Missing Artifact":
        "An ancient artifact has disappeared from a secured museum display.",

    "The Locked Room":
        "A valuable historical document vanished from a locked room.",

    "The Midnight Train":
        "A passenger's confidential briefcase disappeared during a midnight journey.",

    "The Hidden Laboratory":
        "A confidential scientific experiment disappeared from a restricted laboratory.",

    "The Mountain Disappearance":
        "A traveler's diary and personal belongings disappeared overnight.",

    "The Silent Library":
        "A rare manuscript vanished from a restricted archive.",

    "The Corporate Secret":
        "A confidential business proposal disappeared before an important meeting.",

    "The Deserted Lighthouse":
        "The lighthouse emergency signal system was mysteriously disabled.",

    "The Forgotten Photograph":
        "A photograph containing an important historical secret disappeared.",

    "The Vanishing Painting":
        "A rare painting disappeared during a private exhibition."
}


# ============================================================
# CREATE SELECTED CASE
# ============================================================

def create_selected_case(case_type):

    blueprint = get_blueprint_by_type(case_type)

    if blueprint is None:
        raise ValueError("Selected mystery level was not found.")

    case_id = "MV-" + uuid.uuid4().hex[:12].upper()

    # Register exact blueprint evidence strings.
    service.solution_engine.register_solution(
        case_id=case_id,
        solution=blueprint["solution"],
        required_evidence=blueprint["evidence"],
        culprit=blueprint["culprit"]
    )

    # Start the investigation using the existing service.
    service.start_investigation(case_id)

    case = {
        "case_id": case_id,
        "title": blueprint["case_type"],
        "description": blueprint["incident"],
        "location": blueprint["location"],
        "difficulty": "Medium",
        "suspects": list(blueprint["suspects"]),
        "evidence": list(blueprint["evidence"]),
        "culprit": blueprint["culprit"],
        "solution": blueprint["solution"],
        "case_type": blueprint["case_type"]
    }

    return case


# ============================================================
# LEVEL SELECTION SCREEN
# ============================================================

st.markdown("## 🎮 Select Your Mystery")

st.caption(
    "Choose one of the ten investigation missions to begin."
)

level_columns = st.columns(2)

for index, level in enumerate(LEVELS):

    with level_columns[index % 2]:

        st.markdown(
            f"""
            <div class="mv-panel">
                <b>LEVEL {index + 1:02d}</b><br>
                {level}<br>
                <small>{LEVEL_DESCRIPTIONS[level]}</small>
            </div>
            """,
            unsafe_allow_html=True
        )


selected_level = st.selectbox(
    "Choose your investigation",
    LEVELS,
    index=0,
    key="mv_level_picker"
)

selected_blueprint = get_blueprint_by_type(selected_level)

if selected_blueprint:

    st.info(
        f"📍 Location: {selected_blueprint['location']}  |  "
        f"👥 Suspects: {len(selected_blueprint['suspects'])}  |  "
        f"🔎 Evidence: {len(selected_blueprint['evidence'])}"
    )


start_column, reset_column = st.columns(2)

with start_column:

    start_clicked = st.button(
        "🚀 START INVESTIGATION",
        type="primary",
        use_container_width=True
    )

with reset_column:

    reset_clicked = st.button(
        "↻ RESET GAME",
        use_container_width=True
    )


if reset_clicked:

    st.session_state.current_case = None
    st.session_state.backend_result = None
    st.session_state.last_event_id = None
    st.session_state.processed_events = []
    st.session_state.level_started = False
    st.session_state.selected_level = None

    st.rerun()


if start_clicked:

    try:

        new_case = create_selected_case(selected_level)

        st.session_state.current_case = new_case
        st.session_state.selected_level = selected_level
        st.session_state.backend_result = None
        st.session_state.last_event_id = None
        st.session_state.processed_events = []
        st.session_state.level_started = True

        st.rerun()

    except Exception as error:

        st.error(
            f"Could not start investigation: {error}"
        )


# ============================================================
# EVENT PROCESSING
# ============================================================

def process_game_event(event, case):

    if not isinstance(event, dict):
        return None

    event_type = event.get("type") or event.get("event")

    event_id = event.get("event_id")

    if event_id is None:
        event_id = json.dumps(
            event,
            sort_keys=True,
            default=str
        )

    if event_id in st.session_state.processed_events:
        return None

    case_id = case["case_id"]

    result = None

    # --------------------------------------------------------
    # EVIDENCE COLLECTION
    # --------------------------------------------------------

    if event_type == "evidence_collected":

        evidence = event.get("evidence")

        if evidence is None:
            evidence = event.get("evidence_name")

        if evidence is None:
            evidence_id = event.get("evidence_id")

            if evidence_id is not None:
                try:
                    evidence_index = int(
                        str(evidence_id).replace("evidence_", "")
                    ) - 1

                    evidence = case["evidence"][evidence_index]

                except (ValueError, IndexError):
                    evidence = None

        if evidence not in case["evidence"]:
            result = {
                "success": False,
                "message": "Unknown evidence item."
            }

        else:
            result = service.collect_evidence(
                case_id,
                evidence
            )

            if result is None:
                result = {
                    "success": True,
                    "message": "Evidence collection processed."
                }

    # --------------------------------------------------------
    # SUSPECT INTERVIEW
    # --------------------------------------------------------

    elif event_type == "suspect_interview":

        suspect = event.get("suspect")

        if suspect not in case["suspects"]:
            result = {
                "success": False,
                "message": "Unknown suspect."
            }

        else:

            result = service.investigation_engine.interview_suspect(
                case_id,
                suspect
            )

            if result is None:
                result = {
                    "success": True,
                    "message": "Suspect interview processed."
                }

    # --------------------------------------------------------
    # FINAL ACCUSATION
    # --------------------------------------------------------

    elif event_type == "accusation":

        accused = event.get("suspect")

        if accused is None:
            accused = event.get("accused_suspect")

        if accused not in case["suspects"]:

            result = {
                "success": False,
                "message": "Invalid suspect selected."
            }

        else:

            progress = service.get_investigation_progress(
                case_id
            )

            if not isinstance(progress, dict):
                progress = {}

            collected = progress.get(
                "collected_evidence",
                []
            )

            result = service.verify_solution(
                case_id,
                collected,
                accused_suspect=accused
            )

    else:

        result = {
            "success": False,
            "message": f"Unknown game event: {event_type}"
        }

    st.session_state.processed_events.append(event_id)

    if len(st.session_state.processed_events) > 300:
        st.session_state.processed_events = (
            st.session_state.processed_events[-200:]
        )

    st.session_state.last_event_id = event_id

    st.session_state.backend_result = make_json_safe(result)

    return result


# ============================================================
# ACTIVE GAME
# ============================================================

current_case = st.session_state.current_case

if current_case is None:

    st.markdown("---")

    st.info(
        "Select a mystery level and press START INVESTIGATION "
        "to enter the game."
    )

else:

    case_id = current_case["case_id"]

    st.markdown("---")

    st.markdown(
        f"## 🔍 {current_case['title']}"
    )

    st.markdown(
        f"**Location:** {current_case['location']}"
    )

    st.write(current_case["description"])

    # --------------------------------------------------------
    # CASE DATA FOR FRONTEND
    # --------------------------------------------------------

    case_data = {
        "case_id": current_case["case_id"],
        "title": current_case["title"],
        "description": current_case["description"],
        "location": current_case["location"],
        "difficulty": current_case["difficulty"],
        "suspects": current_case["suspects"],
        "evidence": current_case["evidence"],
        "case_type": current_case["case_type"]
    }

    case_data = make_json_safe(case_data)

    # --------------------------------------------------------
    # THREE.JS GAME COMPONENT
    # --------------------------------------------------------

    game_response = mystery_game(
        case_data=case_data,
        backend_result=make_json_safe(
            st.session_state.backend_result
        ),
        key="mysteryverse_game"
    )

    # --------------------------------------------------------
    # PROCESS FRONTEND EVENT
    # --------------------------------------------------------

    if isinstance(game_response, dict):

        event_result = process_game_event(
            game_response,
            current_case
        )

        if event_result is not None:
            st.rerun()

    # --------------------------------------------------------
    # INVESTIGATION PROGRESS
    # --------------------------------------------------------

    st.markdown("---")

    st.markdown("## 📊 Investigation Progress")

    try:

        progress = service.get_investigation_progress(
            case_id
        )

        if not isinstance(progress, dict):
            progress = {}

    except Exception as error:

        progress = {
            "error": str(error)
        }

    collected_evidence = progress.get(
        "collected_evidence",
        []
    )

    interviewed_suspects = progress.get(
        "interviewed_suspects",
        []
    )

    evidence_count = len(collected_evidence)

    total_evidence = len(current_case["evidence"])

    interview_count = len(interviewed_suspects)

    total_suspects = len(current_case["suspects"])

    metric1, metric2, metric3 = st.columns(3)

    with metric1:

        st.metric(
            "Evidence",
            f"{evidence_count}/{total_evidence}"
        )

    with metric2:

        st.metric(
            "Interviews",
            f"{interview_count}/{total_suspects}"
        )

    with metric3:

        st.metric(
            "Progress",
            f"{int(evidence_count / total_evidence * 100)}%"
            if total_evidence else "0%"
        )

    st.progress(
        min(
            evidence_count / total_evidence,
            1.0
        ) if total_evidence else 0.0
    )

    # --------------------------------------------------------
    # EVIDENCE STATUS
    # --------------------------------------------------------

    with st.expander("🔎 Evidence Board", expanded=False):

        for evidence in current_case["evidence"]:

            if evidence in collected_evidence:
                st.success("Collected: " + evidence)

            else:
                st.warning("Not collected: " + evidence)

    # --------------------------------------------------------
    # SUSPECT STATUS
    # --------------------------------------------------------

    with st.expander("👥 Suspect Investigation", expanded=False):

        for suspect in current_case["suspects"]:

            if suspect in interviewed_suspects:
                st.success("Interviewed: " + suspect)

            else:
                st.info("Not interviewed: " + suspect)

    # --------------------------------------------------------
    # BACKEND RESULT
    # --------------------------------------------------------

    if st.session_state.backend_result:

        backend_result = st.session_state.backend_result

        if isinstance(backend_result, dict):

            if backend_result.get("success"):

                st.success(
                    backend_result.get(
                        "message",
                        "Investigation completed!"
                    )
                )

                if backend_result.get("solution"):

                    st.markdown("### 🏆 Mystery Solved")

                    st.write(
                        backend_result["solution"]
                    )

                if backend_result.get("culprit"):

                    st.info(
                        "Correct culprit: "
                        + backend_result["culprit"]
                    )

            else:

                st.warning(
                    backend_result.get(
                        "message",
                        "Investigation update received."
                    )
                )

                missing = backend_result.get(
                    "missing_evidence",
                    []
                )

                if missing:

                    st.markdown("**Missing evidence:**")

                    for item in missing:
                        st.write("- " + item)

    # --------------------------------------------------------
    # DEVELOPER INFORMATION
    # --------------------------------------------------------

    with st.expander("⚙️ Developer Information"):

        st.write({
            "case_id": case_id,
            "selected_level": current_case["case_type"],
            "total_suspects": total_suspects,
            "total_evidence": total_evidence,
            "backend_status": "Connected",
            "frontend_status": "Component Loaded"
        })

        st.json(
            make_json_safe(progress)
        )


# ============================================================
# END OF MYSTERYVERSE APP
# ============================================================
