# ============================================================
# MYSTERYVERSE - ADVANCED HYBRID MYSTERY GAME
# Complete Streamlit Application
# ============================================================

import streamlit as st
import json
import uuid
import inspect
from pathlib import Path
from datetime import datetime, timezone

# ------------------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------------------

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).parent.resolve()
FRONTEND_DIR = BASE_DIR / "frontend"
INDEX_FILE = FRONTEND_DIR / "index.html"

# ------------------------------------------------------------
# IMPORT EXISTING PROJECT MODULES
# ------------------------------------------------------------

MysteryService = None
GameIntegration = None
MYSTERY_BLUEPRINTS = []

try:
    from core.mystery_service import MysteryService
except Exception:
    try:
        from mystery_service import MysteryService
    except Exception:
        pass

try:
    from core.game_integration import GameIntegration
except Exception:
    pass

try:
    from mystery_data import get_all_blueprints
    MYSTERY_BLUEPRINTS = get_all_blueprints()
except Exception:
    try:
        from core.mystery_data import get_all_blueprints
        MYSTERY_BLUEPRINTS = get_all_blueprints()
    except Exception:
        try:
            from mystery_blueprints import MYSTERY_BLUEPRINTS
        except Exception:
            pass

# ------------------------------------------------------------
# COMPONENT IMPORT
# ------------------------------------------------------------

mystery_game = None
component_error = None

try:
    from mystery_component import mystery_game
except Exception as error:
    component_error = str(error)

# ------------------------------------------------------------
# HELPERS
# ------------------------------------------------------------

def safe_dict(value):
    if isinstance(value, dict):
        return value

    if hasattr(value, "__dict__"):
        return vars(value)

    return {}


def safe_list(value):
    if value is None:
        return []

    if isinstance(value, list):
        return value

    if isinstance(value, tuple):
        return list(value)

    return []


def get_value(data, *keys, default=None):
    data = safe_dict(data)

    for key in keys:
        if key in data and data[key] is not None:
            return data[key]

    return default


def call_service(method_names, *args, **kwargs):
    """
    Safely call an existing MysteryService method.
    Unknown methods or incompatible signatures are skipped.
    """

    service = st.session_state.get("mystery_service")

    if service is None:
        return None

    for method_name in method_names:
        method = getattr(service, method_name, None)

        if not callable(method):
            continue

        try:
            signature = inspect.signature(method)
            parameters = signature.parameters

            accepted_kwargs = {
                key: value
                for key, value in kwargs.items()
                if key in parameters
            }

            return method(*args, **accepted_kwargs)

        except TypeError:
            try:
                return method(*args)
            except Exception:
                continue

        except Exception:
            continue

    return None


def normalize_blueprint(raw, index=0):
    raw = safe_dict(raw)

    case_type = get_value(
        raw, "case_type", "title", "name",
        default=f"Mystery Case {index + 1}"
    )

    location = get_value(
        raw, "location", "place",
        default="Unknown Location"
    )

    incident = get_value(
        raw, "incident", "description", "story",
        default="A mystery needs to be investigated."
    )

    suspects = safe_list(raw.get("suspects"))
    evidence = safe_list(
        get_value(raw, "evidence", "clues", default=[])
    )

    culprit = get_value(
        raw, "culprit", "killer", "responsible_person",
        default=""
    )

    normalized_suspects = []

    for suspect in suspects:
        if isinstance(suspect, dict):
            name = get_value(
                suspect, "name", "suspect_name",
                default="Unknown Suspect"
            )
            normalized_suspects.append(name)
        else:
            normalized_suspects.append(str(suspect))

    normalized_evidence = []

    for clue in evidence:
        if isinstance(clue, dict):
            clue = get_value(
                clue, "name", "description", "evidence",
                default=str(clue)
            )
        normalized_evidence.append(str(clue))

    return {
        "case_type": str(case_type),
        "location": str(location),
        "incident": str(incident),
        "suspects": normalized_suspects,
        "evidence": normalized_evidence,
        "culprit": str(culprit),
        "difficulty": get_value(
            raw, "difficulty", default="Medium"
        )
    }


def get_blueprints():
    result = []

    for index, blueprint in enumerate(MYSTERY_BLUEPRINTS):
        item = normalize_blueprint(blueprint, index)

        if item["case_type"]:
            result.append(item)

    return result


# ------------------------------------------------------------
# SESSION STATE
# ------------------------------------------------------------

def initialize_session():
    defaults = {
        "mystery_service": None,
        "game_integration": None,
        "current_case": None,
        "collected_evidence": [],
        "interviewed_suspects": [],
        "event_ids": [],
        "investigation_status": "Not Started",
        "last_result": None,
        "case_started_at": None,
        "case_counter": 0
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if (
        st.session_state.mystery_service is None
        and MysteryService is not None
    ):
        try:
            st.session_state.mystery_service = MysteryService()
        except Exception:
            st.session_state.mystery_service = None

    if (
        st.session_state.game_integration is None
        and GameIntegration is not None
        and st.session_state.mystery_service is not None
    ):
        try:
            st.session_state.game_integration = (
                GameIntegration.get_session_instance(
                    st.session_state.mystery_service,
                    st.session_state
                )
            )
        except Exception:
            st.session_state.game_integration = None


initialize_session()


# ------------------------------------------------------------
# CASE CREATION
# ------------------------------------------------------------

def create_new_case(blueprint):
    st.session_state.case_counter += 1

    case_id = (
        "MV-"
        + datetime.now(timezone.utc).strftime("%Y%m%d")
        + "-"
        + str(uuid.uuid4())[:8].upper()
    )

    case = {
        "case_id": case_id,
        "case_type": blueprint["case_type"],
        "location": blueprint["location"],
        "incident": blueprint["incident"],
        "suspects": blueprint["suspects"],
        "evidence": blueprint["evidence"],
        "culprit": blueprint["culprit"],
        "difficulty": blueprint["difficulty"],
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    # Try existing backend case-generation methods.
    generated = call_service(
        [
            "create_dynamic_case",
            "create_case"
        ],
        blueprint
    )

    if generated is not None:
        generated_data = safe_dict(generated)

        if generated_data:
            case["backend_case"] = generated_data

            case["case_id"] = get_value(
                generated_data,
                "case_id",
                "id",
                default=case_id
            )

    st.session_state.current_case = case
    st.session_state.collected_evidence = []
    st.session_state.interviewed_suspects = []
    st.session_state.event_ids = []
    st.session_state.investigation_status = "In Progress"
    st.session_state.last_result = None
    st.session_state.case_started_at = (
        datetime.now(timezone.utc).isoformat()
    )

    # Try to start investigation in existing service.
    call_service(
        ["start_investigation"],
        case["case_id"]
    )

    integration = st.session_state.get("game_integration")

    if integration is not None:
        try:
            integration.register_case(case)
        except Exception:
            pass

    return case


# ------------------------------------------------------------
# EVENT PROCESSING
# ------------------------------------------------------------

def process_game_event(event):
    if not isinstance(event, dict):
        return

    event_id = str(event.get("event_id", ""))

    if event_id and event_id in st.session_state.event_ids:
        return

    if event_id:
        st.session_state.event_ids.append(event_id)
        st.session_state.event_ids = (
            st.session_state.event_ids[-300:]
        )

    case = st.session_state.current_case

    if not case:
        return

    event_case_id = event.get("case_id")

    if event_case_id and str(event_case_id) != str(case["case_id"]):
        return

    event_type = str(
        event.get("type", event.get("event", ""))
    ).lower()

    # ---------------- EVIDENCE COLLECTION ----------------

    if event_type in (
        "evidence_collected",
        "collect_evidence",
        "evidence"
    ):
        evidence_name = event.get(
            "evidence",
            event.get("evidence_name", "")
        )

        evidence_name = str(evidence_name)

        if (
            evidence_name in case["evidence"]
            and evidence_name not in st.session_state.collected_evidence
        ):
            st.session_state.collected_evidence.append(
                evidence_name
            )

            call_service(
                ["collect_evidence"],
                case["case_id"],
                evidence_name
            )

            integration = st.session_state.get("game_integration")

            if integration is not None:
                try:
                    integration.collect_evidence(
                        case["case_id"],
                        evidence_name,
                        event_id=event_id or None
                    )
                except Exception:
                    pass

    # ---------------- SUSPECT INTERVIEW ----------------

    elif event_type in (
        "suspect_interview",
        "interview_suspect",
        "interview"
    ):
        suspect_name = event.get(
            "suspect",
            event.get("suspect_name", "")
        )

        suspect_name = str(suspect_name)

        if (
            suspect_name in case["suspects"]
            and suspect_name not in st.session_state.interviewed_suspects
        ):
            st.session_state.interviewed_suspects.append(
                suspect_name
            )

            call_service(
                ["interview_suspect", "record_interview"],
                case["case_id"],
                suspect_name
            )

            integration = st.session_state.get("game_integration")

            if integration is not None:
                try:
                    integration.interview_suspect(
                        case["case_id"],
                        suspect_name,
                        event_id=event_id or None
                    )
                except Exception:
                    pass

    # ---------------- ACCUSATION ----------------

    elif event_type in (
        "accusation",
        "final_accusation",
        "verify_solution"
    ):
        accused = event.get(
            "accused_suspect",
            event.get("suspect", "")
        )

        verify_accusation(str(accused))


# ------------------------------------------------------------
# SOLUTION VERIFICATION
# ------------------------------------------------------------

def verify_accusation(accused_suspect):
    case = st.session_state.current_case

    if not case:
        return

    required_evidence = case["evidence"]
    collected = st.session_state.collected_evidence

    missing = [
        item for item in required_evidence
        if item not in collected
    ]

    if missing:
        st.session_state.last_result = {
            "success": False,
            "message": "You must collect all required evidence first.",
            "missing_evidence": missing
        }
        return

    if accused_suspect not in case["suspects"]:
        st.session_state.last_result = {
            "success": False,
            "message": "Invalid suspect selected."
        }
        return

    # Prefer the existing backend verification method.
    backend_result = call_service(
        ["verify_solution"],
        case["case_id"],
        collected,
        accused_suspect=accused_suspect
    )

    integration = st.session_state.get("game_integration")

    if integration is not None:
        try:
            integration_result = integration.verify_accusation(
                case["case_id"],
                accused_suspect
            )

            if integration_result is not None:
                backend_result = integration_result
        except Exception:
            pass

    # Local verification against the blueprint's culprit.
    correct = (
        bool(case["culprit"])
        and accused_suspect.strip().casefold()
        == case["culprit"].strip().casefold()
    )

    st.session_state.last_result = {
        "success": correct,
        "message": (
            "Case solved! Correct suspect identified."
            if correct
            else "Incorrect accusation. Review the evidence and try again."
        ),
        "accused_suspect": accused_suspect,
        "backend_result": str(backend_result)
        if backend_result is not None else None
    }

    if correct:
        st.session_state.investigation_status = "Completed"

# ============================================================
# GAME DATA FOR FRONTEND
# ============================================================

def build_frontend_payload():
    case = st.session_state.current_case

    if not case:
        return {}

    return {
        "case_id": str(case["case_id"]),
        "case_type": case["case_type"],
        "location": case["location"],
        "incident": case["incident"],
        "difficulty": case["difficulty"],
        "suspects": list(case["suspects"]),
        "evidence": list(case["evidence"]),
        "collected_evidence": list(
            st.session_state.collected_evidence
        ),
        "interviewed_suspects": list(
            st.session_state.interviewed_suspects
        ),
        "investigation_status": (
            st.session_state.investigation_status
        )
    }


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>
    .stApp {
        background: #080d18;
        color: #e8edf7;
    }

    h1, h2, h3 {
        color: #e8c36a !important;
    }

    .mv-header {
        text-align: center;
        padding: 16px 8px;
        border-bottom: 1px solid #35425a;
        margin-bottom: 18px;
    }

    .mv-subtitle {
        color: #9eabc2;
        letter-spacing: 3px;
        font-size: 12px;
    }

    .mv-panel {
        background: #111b2c;
        border: 1px solid #293951;
        border-radius: 12px;
        padding: 14px;
        margin-bottom: 12px;
    }

    .mv-stat {
        background: #111b2c;
        border: 1px solid #293951;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
    }

    .mv-stat-number {
        color: #e8c36a;
        font-size: 24px;
        font-weight: bold;
    }

    .mv-stat-label {
        color: #9eabc2;
        font-size: 12px;
    }

    .stButton > button {
        background: #b78b3d;
        color: #101521;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        min-height: 42px;
    }

    .stButton > button:hover {
        background: #e8c36a;
        color: #101521;
    }

    [data-testid="stMetricValue"] {
        color: #e8c36a;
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
        ADVANCED HYBRID MYSTERY INVESTIGATION
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.title("🕵️ Investigator Panel")

    st.write("**Game Status**")

    if st.session_state.current_case:
        st.success("Investigation Active")
    else:
        st.info("No active investigation")

    st.divider()

    if st.button("🔄 Reset Current Case", use_container_width=True):
        st.session_state.current_case = None
        st.session_state.collected_evidence = []
        st.session_state.interviewed_suspects = []
        st.session_state.event_ids = []
        st.session_state.investigation_status = "Not Started"
        st.session_state.last_result = None
        st.rerun()

    st.caption("MYSTERYVERSE • Investigation System")


# ============================================================
# CASE SELECTION SCREEN
# ============================================================

blueprints = get_blueprints()

if not st.session_state.current_case:

    st.subheader("Choose Your Mystery")

    st.write(
        "Select a case to enter its investigation environment."
    )

    if not blueprints:
        st.error(
            "Mystery blueprints could not be loaded. "
            "Check mystery_data.py and its get_all_blueprints() function."
        )

        st.stop()

    case_names = [
        item["case_type"] for item in blueprints
    ]

    selected_name = st.selectbox(
        "Select Mystery Level",
        case_names
    )

    selected_blueprint = next(
        item for item in blueprints
        if item["case_type"] == selected_name
    )

    st.markdown(
        f"""
        <div class="mv-panel">
            <h3>{selected_blueprint["case_type"]}</h3>
            <p><b>Location:</b> {selected_blueprint["location"]}</p>
            <p>{selected_blueprint["incident"]}</p>
            <p><b>Difficulty:</b> {selected_blueprint["difficulty"]}</p>
            <p><b>Suspects:</b> {len(selected_blueprint["suspects"])}</p>
            <p><b>Evidence:</b> {len(selected_blueprint["evidence"])}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "▶ START INVESTIGATION",
        use_container_width=True
    ):
        create_new_case(selected_blueprint)
        st.rerun()

    st.stop()


# ============================================================
# ACTIVE CASE SCREEN
# ============================================================

case = st.session_state.current_case

st.subheader(f"📁 {case['case_type']}")

st.markdown(
    f"""
    <div class="mv-panel">
        <b>Case ID:</b> {case["case_id"]}<br>
        <b>Location:</b> {case["location"]}<br>
        <b>Incident:</b> {case["incident"]}
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 3D GAME COMPONENT
# ============================================================

if component_error:
    st.error("3D component import failed.")
    st.code(component_error)

elif not INDEX_FILE.exists():
    st.error(
        "frontend/index.html not found. "
        "Check that the file is inside the frontend folder."
    )

elif mystery_game is None:
    st.error("MYSTERYVERSE component is not available.")

else:
    frontend_data = build_frontend_payload()

    try:
        game_event = mystery_game(
            case_data=frontend_data,
            key="mysteryverse_game_component"
        )

        if isinstance(game_event, dict):
            process_game_event(game_event)

    except Exception as error:
        st.error("3D Game Component Error")
        st.code(str(error))


# ============================================================
# INVESTIGATION PROGRESS
# ============================================================

st.divider()
st.subheader("📊 Investigation Progress")

total_evidence = len(case["evidence"])
collected_count = len(
    st.session_state.collected_evidence
)

total_suspects = len(case["suspects"])
interviewed_count = len(
    st.session_state.interviewed_suspects
)

progress_col1, progress_col2, progress_col3 = st.columns(3)

with progress_col1:
    st.metric(
        "Evidence",
        f"{collected_count}/{total_evidence}"
    )

with progress_col2:
    st.metric(
        "Interviews",
        f"{interviewed_count}/{total_suspects}"
    )

with progress_col3:
    st.metric(
        "Status",
        st.session_state.investigation_status
    )

if total_evidence:
    st.progress(
        min(collected_count / total_evidence, 1.0)
    )

with st.expander("Collected Evidence", expanded=False):
    if st.session_state.collected_evidence:
        for item in st.session_state.collected_evidence:
            st.write("🔎", item)
    else:
        st.info("No evidence collected yet.")


with st.expander("Interviewed Suspects", expanded=False):
    if st.session_state.interviewed_suspects:
        for item in st.session_state.interviewed_suspects:
            st.write("🗣️", item)
    else:
        st.info("No suspect interviewed yet.")


# ============================================================
# SUSPECT INTERVIEW FALLBACK
# ============================================================

st.divider()
st.subheader("🗣️ Suspect Interview")

selected_suspect = st.selectbox(
    "Choose a suspect",
    case["suspects"],
    key="manual_suspect_select"
)

if st.button("Record Interview", use_container_width=True):
    if selected_suspect not in st.session_state.interviewed_suspects:

        st.session_state.interviewed_suspects.append(
            selected_suspect
        )

        call_service(
            ["interview_suspect", "record_interview"],
            case["case_id"],
            selected_suspect
        )

        integration = st.session_state.get("game_integration")

        if integration is not None:
            try:
                integration.interview_suspect(
                    case["case_id"],
                    selected_suspect
                )
            except Exception:
                pass

        st.success("Interview recorded.")
        st.rerun()

    else:
        st.info("This suspect has already been interviewed.")


# ============================================================
# FINAL ACCUSATION
# ============================================================

st.divider()
st.subheader("⚖️ Final Accusation")

st.write(
    "Collect all required evidence before submitting your accusation."
)

accused_suspect = st.selectbox(
    "Who do you accuse?",
    case["suspects"],
    key="final_accusation_select"
)

if st.button(
    "🔍 VERIFY MY SOLUTION",
    use_container_width=True
):
    verify_accusation(accused_suspect)
    st.rerun()


# ============================================================
# RESULT DISPLAY
# ============================================================

result = st.session_state.last_result

if result:
    st.divider()
    st.subheader("📋 Investigation Result")

    if result.get("success"):
        st.success(result.get("message", "Case solved!"))
        st.balloons()
    else:
        st.error(result.get("message", "Investigation incomplete."))

        missing = result.get("missing_evidence", [])

        if missing:
            st.write("**Evidence still required:**")

            for item in missing:
                st.write("🔒", item)


# ============================================================
# BACKEND STATUS
# ============================================================

with st.expander("Developer / Backend Status", expanded=False):

    st.write({
        "Frontend Folder": FRONTEND_DIR.exists(),
        "Index HTML": INDEX_FILE.exists(),
        "Component Imported": mystery_game is not None,
        "Backend Service": (
            st.session_state.mystery_service is not None
        ),
        "Game Integration": (
            st.session_state.game_integration is not None
        ),
        "Case ID": case["case_id"],
        "Collected Evidence": collected_count,
        "Interviewed Suspects": interviewed_count,
        "Investigation Status": (
            st.session_state.investigation_status
        )
    })


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.markdown(
    "<center style='color:#8290a8'>"
    "MYSTERYVERSE • Advanced Hybrid Mystery Game"
    "</center>",
    unsafe_allow_html=True
)