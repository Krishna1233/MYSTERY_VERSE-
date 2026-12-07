import streamlit as st
import json
from pathlib import Path

# ============================================================
# MYSTERYVERSE - ADVANCED HYBRID MYSTERY GAME
# Dynamic Case + 3D Frontend + Python Backend Integration
# ============================================================

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🔍",
    layout="wide"
)

from mystery_component import mystery_game
from core.mystery_service import MysteryService


# ============================================================
# 1. BACKEND INITIALIZATION
# ============================================================

if "mystery_service" not in st.session_state:
    st.session_state.mystery_service = MysteryService()

service = st.session_state.mystery_service


# ============================================================
# 2. SESSION STATE
# ============================================================

if "current_case" not in st.session_state:
    st.session_state.current_case = service.create_case()

if "last_event_id" not in st.session_state:
    st.session_state.last_event_id = None

if "backend_result" not in st.session_state:
    st.session_state.backend_result = None


case = st.session_state.current_case
case_id = case.case_id

service.start_investigation(case_id)


# ============================================================
# 3. JSON SAFE CONVERSION
# ============================================================

def make_json_safe(value):

    if hasattr(value, "__dict__"):
        return {
            str(key): make_json_safe(val)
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


# ============================================================
# 4. DYNAMIC ITEM HELPERS
# ============================================================

def get_item_value(item, *keys, default=""):
    """
    Safely get a value from dict or object.
    Skips methods/callables so we don't store things like
    <built-in method title of str object ...>
    """
    # 1. Agar dict hai
    if isinstance(item, dict):
        for key in keys:
            value = item.get(key)
            if value is not None and not callable(value):
                return value

    # 2. Agar object hai
    for key in keys:
        if hasattr(item, key):
            value = getattr(item, key)

            # Method ya function ko skip karo
            if callable(value):
                continue

            if value is not None:
                return value

    return default


def prepare_game_items(items, item_type):

    prepared = []

    for index, item in enumerate(items or []):

        item_data = make_json_safe(item)

        if isinstance(item_data, dict):
            entry = dict(item_data)
        else:
            entry = {"details": item_data}

        if item_type == "evidence":

            item_id = get_item_value(
                item,
                "evidence_id",
                "id",
                default=f"evidence_{index + 1}"
            )

            name = get_item_value(
                item,
                "name",
                "evidence_name",
                "title",
                "description",
                default=f"Evidence {index + 1}"
            )

        else:

            item_id = get_item_value(
                item,
                "suspect_id",
                "id",
                default=f"suspect_{index + 1}"
            )

            name = get_item_value(
                item,
                "name",
                "suspect_name",
                default=f"Suspect {index + 1}"
            )

        # Force string conversion (extra safety)
        entry["id"] = str(item_id) if item_id is not None else f"{item_type}_{index + 1}"
        entry["name"] = str(name) if name is not None else f"{item_type.capitalize()} {index + 1}"
        entry["details"] = item_data

        prepared.append(entry)

    return prepared


# ============================================================
# 5. DYNAMIC CASE DATA
# ============================================================

game_suspects = prepare_game_items(
    case.suspects,
    "suspect"
)

game_evidence = prepare_game_items(
    case.evidence,
    "evidence"
)

case_data = {
    "case_id": str(case.case_id),
    "title": str(case.title),
    "description": str(case.description),
    "location": str(case.location),
    "difficulty": str(case.difficulty),
    "suspects": game_suspects,
    "evidence": game_evidence
}


# ============================================================
# 6. EVIDENCE LOOKUP
# ============================================================

def get_evidence_name(event):

    evidence_id = event.get("evidence_id")
    evidence_name = event.get("evidence")

    if evidence_id is not None:

        for item in game_evidence:
            if str(item["id"]) == str(evidence_id):
                return item["name"]

        return None

    if isinstance(evidence_name, str):
        if any(
            item["name"] == evidence_name
            for item in game_evidence
        ):
            return evidence_name

    return None


# ============================================================
# 7. EVENT PROCESSING
# ============================================================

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


    # --------------------------------------------------------
    # EVIDENCE COLLECTION
    # --------------------------------------------------------

    if event_type == "evidence_collected":

        evidence_name = get_evidence_name(event)

        if not evidence_name:
            return {
                "success": False,
                "message": "Evidence not found in this case."
            }

        result = service.collect_evidence(
            case_id,
            evidence_name
        )

        return {
            "success": bool(result),
            "message": (
                "Evidence saved successfully."
                if result
                else "Evidence could not be saved."
            )
        }


    # --------------------------------------------------------
    # SUSPECT INTERVIEW
    # --------------------------------------------------------

    if event_type == "suspect_interview":

        suspect_name = event.get("suspect")

        valid_names = [
            item["name"] for item in game_suspects
        ]

        if suspect_name not in valid_names:
            return {
                "success": False,
                "message": "Invalid suspect."
            }

        try:

            result = (
                service.investigation_engine
                .interview_suspect(
                    case_id,
                    suspect_name
                )
            )

            return {
                "success": bool(result),
                "message": (
                    "Interview recorded."
                    if result
                    else "Interview could not be recorded."
                )
            }

        except Exception:
            return {
                "success": False,
                "message": "Interview could not be recorded."
            }


    # --------------------------------------------------------
    # FINAL ACCUSATION
    # --------------------------------------------------------

    if event_type == "accusation":

        accused = event.get("suspect")

        valid_names = [
            item["name"] for item in game_suspects
        ]

        if accused not in valid_names:
            return {
                "success": False,
                "message": "Invalid accusation."
            }

        progress = service.get_investigation_progress(
            case_id
        )

        collected = []

        if isinstance(progress, dict):
            collected = progress.get(
                "collected_evidence",
                []
            )

        result = service.verify_solution(
            case_id,
            collected,
            accused_suspect=accused
        )

        safe_result = make_json_safe(result)

        if (
            isinstance(safe_result, dict)
            and safe_result.get("success")
        ):
            try:
                service.investigation_engine.close_investigation(
                    case_id
                )
            except Exception:
                pass

        return safe_result


    return {
        "success": False,
        "message": "Unknown game event."
    }


# ============================================================
# 8. GAME HEADER
# ============================================================

st.title("🔍 MYSTERYVERSE")

st.caption(
    "Explore the mystery. Discover clues. Solve the case."
)

st.divider()

st.subheader(case.title)

st.write(case.description)

col1, col2 = st.columns(2)

with col1:
    st.caption(f"📍 Location: {case.location}")

with col2:
    st.caption(f"🎯 Difficulty: {case.difficulty}")


# ============================================================
# 9. 3D GAME COMPONENT
# ============================================================

event = mystery_game(
    case_data=case_data,
    backend_result=st.session_state.backend_result,
    key="mysteryverse_game"
)


# ============================================================
# 10. RECEIVE GAME EVENTS
# ============================================================

if event:

    result = process_event(event)

    if result is not None:

        st.session_state.backend_result = result

        st.rerun()


# ============================================================
# 11. INVESTIGATION DASHBOARD
# ============================================================

progress = service.get_investigation_progress(
    case_id
)

if isinstance(progress, dict):

    st.divider()

    st.subheader("📋 Investigation Progress")

    st.json(make_json_safe(progress))


# ============================================================
# 12. BACKEND RESULT
# ============================================================

if st.session_state.backend_result:

    result = st.session_state.backend_result

    st.divider()

    if result.get("success"):

        st.success(
            result.get(
                "message",
                "Case completed successfully!"
            )
        )

        if result.get("solution"):

            st.subheader("🔐 Case Solution")

            st.write(result["solution"])

    else:

        st.warning(
            result.get(
                "message",
                "Keep investigating."
            )
        )


# ============================================================
# 13. DEBUG INFORMATION
# ============================================================

with st.expander("Developer Information"):

    st.write("Case ID:", case_id)

    st.write(
        "Total Suspects:",
        len(game_suspects)
    )

    st.write(
        "Total Evidence:",
        len(game_evidence)
    )

    st.write("Backend Status: Connected")

    st.write(
        "Frontend Folder:",
        (Path(__file__).parent / "frontend").exists()
    )

    st.write(
        "Index HTML:",
        (
            Path(__file__).parent
            / "frontend"
            / "index.html"
        ).exists()
    )