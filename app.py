
# ============================================================
# MYSTERYVERSE - ADVANCED HYBRID MYSTERY GAME
# COMPLETE STREAMLIT APPLICATION
# PART 1 OF 2
# ============================================================

import streamlit as st
import json
import uuid
import inspect
from pathlib import Path
from datetime import datetime, timezone


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="MYSTERYVERSE",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).parent.resolve()
FRONTEND_DIR = BASE_DIR / "frontend"
INDEX_FILE = FRONTEND_DIR / "index.html"
ROOM_FILE = FRONTEND_DIR / "room_system.js"


# ============================================================
# IMPORT EXISTING PROJECT MODULES
# ============================================================

MysteryService = None
GameIntegration = None
MysteryCase = None

MYSTERY_BLUEPRINTS = []

IMPORT_ERRORS = {}


try:
    from core.mystery_service import MysteryService
except Exception as error:
    IMPORT_ERRORS["MysteryService"] = str(error)

try:
    from core.game_integration import GameIntegration
except Exception as error:
    IMPORT_ERRORS["GameIntegration"] = str(error)

try:
    from core.mystery_case import MysteryCase
except Exception as error:
    IMPORT_ERRORS["MysteryCase"] = str(error)


# ============================================================
# BLUEPRINT IMPORT
# ============================================================

try:
    from core.mystery_data import get_all_blueprints

    MYSTERY_BLUEPRINTS = get_all_blueprints()

except Exception as error:

    IMPORT_ERRORS["Blueprints"] = str(error)

    try:
        from core.mystery_blueprints import MYSTERY_BLUEPRINTS
    except Exception:
        MYSTERY_BLUEPRINTS = []


# ============================================================
# COMPONENT IMPORT
# ============================================================

mystery_game = None
component_error = None

try:
    from mystery_component import mystery_game

except Exception as error:
    component_error = str(error)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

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


def safe_call(method, *args, **kwargs):
    """
    Call a method using only supported keyword arguments.
    """

    if not callable(method):
        return None

    try:

        signature = inspect.signature(method)

        parameters = signature.parameters

        accepts_extra_kwargs = any(
            parameter.kind == inspect.Parameter.VAR_KEYWORD
            for parameter in parameters.values()
        )

        if accepts_extra_kwargs:
            accepted_kwargs = kwargs
        else:
            accepted_kwargs = {
                key: value
                for key, value in kwargs.items()
                if key in parameters
            }

        return method(*args, **accepted_kwargs)

    except Exception:
        return None


def call_service(method_names, *args, **kwargs):
    """
    Try compatible methods from MysteryService.
    """

    service = st.session_state.get("mystery_service")

    if service is None:
        return None

    for method_name in method_names:

        method = getattr(service, method_name, None)

        if not callable(method):
            continue

        try:

            return safe_call(
                method,
                *args,
                **kwargs
            )

        except Exception:
            continue

    return None


# ============================================================
# BLUEPRINT NORMALIZATION
# ============================================================

def normalize_blueprint(raw, index=0):

    raw = safe_dict(raw)

    case_type = get_value(
        raw,
        "case_type",
        "title",
        "name",
        default=f"Mystery Case {index + 1}"
    )

    location = get_value(
        raw,
        "location",
        "place",
        default="Unknown Location"
    )

    incident = get_value(
        raw,
        "incident",
        "description",
        "story",
        default="A mystery needs to be investigated."
    )

    suspects = safe_list(
        raw.get("suspects")
    )

    evidence = safe_list(
        get_value(
            raw,
            "evidence",
            "clues",
            default=[]
        )
    )

    culprit = get_value(
        raw,
        "culprit",
        "killer",
        "responsible_person",
        default=""
    )

    normalized_suspects = []

    for suspect in suspects:

        if isinstance(suspect, dict):

            name = get_value(
                suspect,
                "name",
                "suspect_name",
                default="Unknown Suspect"
            )

            normalized_suspects.append(str(name))

        else:

            normalized_suspects.append(str(suspect))


    normalized_evidence = []

    for clue in evidence:

        if isinstance(clue, dict):

            clue = get_value(
                clue,
                "name",
                "description",
                "evidence",
                default=str(clue)
            )

        normalized_evidence.append(str(clue))


    return {
        "case_type": str(case_type),
        "title": str(case_type),
        "location": str(location),
        "incident": str(incident),
        "description": str(incident),
        "suspects": normalized_suspects,
        "evidence": normalized_evidence,
        "culprit": str(culprit),
        "difficulty": str(
            get_value(
                raw,
                "difficulty",
                default="Medium"
            )
        )
    }


def get_blueprints():

    result = []

    source = MYSTERY_BLUEPRINTS

    if isinstance(source, dict):
        source = list(source.values())

    for index, blueprint in enumerate(safe_list(source)):

        item = normalize_blueprint(
            blueprint,
            index
        )

        if item["case_type"]:
            result.append(item)

    return result


# ============================================================
# DEFAULT 10 MYSTERY LEVELS
# Used only when blueprint import is unavailable.
# ============================================================

DEFAULT_LEVELS = [

    {
        "case_type": "The Missing Artifact",
        "location": "Forgotten Museum",
        "incident": "A priceless ancient artifact has disappeared.",
        "suspects": [
            "Adrian Vale",
            "Marcus Reed",
            "Elena Cross"
        ],
        "evidence": [
            "Broken Display Glass",
            "Security Footage",
            "Dusty Footprints",
            "Museum Access Log"
        ],
        "culprit": "Marcus Reed",
        "difficulty": "Medium"
    },

    {
        "case_type": "The Locked Room",
        "location": "Abandoned Mansion",
        "incident": "A mysterious incident occurred inside a locked room.",
        "suspects": [
            "Victor Hale",
            "Isabella Gray",
            "Thomas Black"
        ],
        "evidence": [
            "Locked Door",
            "Hidden Key",
            "Window Scratches",
            "Old Letter"
        ],
        "culprit": "Victor Hale",
        "difficulty": "Hard"
    },

    {
        "case_type": "The Midnight Train",
        "location": "Old Railway Station",
        "incident": "A confidential briefcase disappeared during a midnight journey.",
        "suspects": [
            "Daniel Cross",
            "Sarah Miller",
            "Robert Kane"
        ],
        "evidence": [
            "Ticket Stub",
            "Compartment Key",
            "Train Schedule",
            "Luggage Mark"
        ],
        "culprit": "Daniel Cross",
        "difficulty": "Medium"
    },

    {
        "case_type": "The Hidden Laboratory",
        "location": "Underground Research Facility",
        "incident": "A secret research sample has vanished.",
        "suspects": [
            "Dr. Aaron",
            "Nina Cole",
            "Ethan Brooks"
        ],
        "evidence": [
            "Lab Access Card",
            "Chemical Sample",
            "Broken Sensor",
            "Computer Log"
        ],
        "culprit": "Nina Cole",
        "difficulty": "Hard"
    },

    {
        "case_type": "The Vanishing Painting",
        "location": "Royal Art Gallery",
        "incident": "A rare painting disappeared during a private exhibition.",
        "suspects": [
            "Oliver Grant",
            "Sophia Lane",
            "Henry Moore"
        ],
        "evidence": [
            "Empty Frame",
            "Paint Marks",
            "Guest Register",
            "Storage Key"
        ],
        "culprit": "Sophia Lane",
        "difficulty": "Medium"
    },

    {
        "case_type": "The Mountain Disappearance",
        "location": "Mountain Guest House",
        "incident": "A guest disappeared during a stormy night.",
        "suspects": [
            "James Hill",
            "Clara Wood",
            "Peter Stone"
        ],
        "evidence": [
            "Wet Footprints",
            "Torn Map",
            "Room Register",
            "Broken Compass"
        ],
        "culprit": "Peter Stone",
        "difficulty": "Hard"
    },

    {
        "case_type": "The Silent Library",
        "location": "Ancient City Library",
        "incident": "A rare manuscript vanished from a restricted archive.",
        "suspects": [
            "Arthur Bell",
            "Maya Scott",
            "Edward King"
        ],
        "evidence": [
            "Library Card",
            "Dust Trail",
            "Hidden Note",
            "Archive Record"
        ],
        "culprit": "Maya Scott",
        "difficulty": "Medium"
    },

    {
        "case_type": "The Corporate Secret",
        "location": "Glass Tower Office",
        "incident": "A confidential business proposal disappeared before an important meeting.",
        "suspects": [
            "Company Director",
            "Personal Assistant",
            "IT Manager"
        ],
        "evidence": [
            "Access Log",
            "Deleted Email",
            "Office Keycard",
            "Printer Record"
        ],
        "culprit": "IT Manager",
        "difficulty": "Hard"
    },

    {
        "case_type": "The Deserted Lighthouse",
        "location": "Coastal Lighthouse",
        "incident": "The lighthouse signal stopped and its keeper disappeared.",
        "suspects": [
            "Harbor Master",
            "Keeper Assistant",
            "Fishing Captain"
        ],
        "evidence": [
            "Signal Log",
            "Wet Rope",
            "Broken Lantern",
            "Harbor Map"
        ],
        "culprit": "Keeper Assistant",
        "difficulty": "Hard"
    },

    {
        "case_type": "The Forgotten Photograph",
        "location": "Historic Photography Studio",
        "incident": "A photograph containing a hidden secret disappeared.",
        "suspects": [
            "Studio Owner",
            "Photographer",
            "Collector"
        ],
        "evidence": [
            "Negative Film",
            "Camera Record",
            "Darkroom Key",
            "Torn Photograph"
        ],
        "culprit": "Photographer",
        "difficulty": "Medium"
    }

]


# ============================================================
# FINAL LEVEL LIST
# ============================================================

LEVELS = get_blueprints()

if not LEVELS:
    LEVELS = [
        normalize_blueprint(item, index)
        for index, item in enumerate(DEFAULT_LEVELS)
    ]


# ============================================================
# SESSION STATE
# ============================================================

def initialize_session():

    defaults = {

        "mystery_service": None,
        "game_integration": None,
        "current_case": None,

        "selected_level": None,

        "collected_evidence": [],
        "interviewed_suspects": [],

        "event_ids": [],

        "investigation_status": "Not Started",

        "last_result": None,

        "case_started_at": None,

        "case_counter": 0,

        "backend_error": None,

        "frontend_error": None,

        "game_event": None
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


initialize_session()


# ============================================================
# BACKEND SERVICE INITIALIZATION
# ============================================================

def initialize_backend():

    if st.session_state.mystery_service is not None:
        return st.session_state.mystery_service

    if MysteryService is None:
        st.session_state.backend_error = (
            "MysteryService import failed."
        )
        return None

    try:

        service = MysteryService()

        st.session_state.mystery_service = service

        if GameIntegration is not None:

            try:

                integration = GameIntegration.get_session_instance(
                    service,
                    st.session_state
                )

                st.session_state.game_integration = integration

            except Exception:
                st.session_state.game_integration = None

        return service

    except Exception as error:

        st.session_state.backend_error = str(error)

        return None


 
# ============================================================
# MYSTERYVERSE - ADVANCED HYBRID MYSTERY GAME
# APP.PY - PART 2 OF 2
# ============================================================


# ============================================================
# CASE CREATION
# ============================================================

def create_selected_case(level):

    service = initialize_backend()

    if service is None:
        return None

    case_type = level["case_type"]

    case = None

    # Try selected-level backend method first.

    for method_name in [
        "create_selected_level_case",
        "create_case_by_type",
        "generate_case_by_type"
    ]:

        method = getattr(service, method_name, None)

        if callable(method):

            try:

                case = safe_call(
                    method,
                    case_type
                )

                if case is not None:
                    break

            except Exception:
                continue

    # If selected-level method is unavailable,
    # use the existing dynamic case generator.

    if case is None:

        generator = getattr(
            service,
            "dynamic_case_generator",
            None
        )

        if generator is not None:

            for method_name in [
                "generate_case_by_type",
                "generate_case"
            ]:

                method = getattr(
                    generator,
                    method_name,
                    None
                )

                if callable(method):

                    try:

                        if method_name == "generate_case_by_type":
                            case = method(case_type)
                        else:
                            case = method()

                        if case is not None:
                            break

                    except Exception:
                        continue

    # Final fallback: existing service create_case.

    if case is None:

        method = getattr(
            service,
            "create_case",
            None
        )

        if callable(method):

            try:
                case = method()
            except Exception as error:
                st.session_state.backend_error = str(error)

    if case is None:
        return None

    # Start investigation if supported.

    case_id = getattr(
        case,
        "case_id",
        None
    )

    if case_id:

        call_service(
            ["start_investigation"],
            case_id
        )

    st.session_state.current_case = case

    st.session_state.selected_level = level

    st.session_state.collected_evidence = []

    st.session_state.interviewed_suspects = []

    st.session_state.event_ids = []

    st.session_state.investigation_status = "In Progress"

    st.session_state.case_started_at = (
        datetime.now(timezone.utc).isoformat()
    )

    st.session_state.case_counter += 1

    return case


# ============================================================
# CURRENT CASE DATA
# ============================================================

def get_current_case_data():

    case = st.session_state.current_case

    if case is None:
        return {}

    data = safe_dict(case)

    level = st.session_state.selected_level or {}

    return {

        "case_id": get_value(
            data,
            "case_id",
            default="CASE-UNKNOWN"
        ),

        "title": get_value(
            data,
            "title",
            "case_type",
            default=level.get("title", "Mystery Case")
        ),

        "description": get_value(
            data,
            "description",
            "incident",
            default=level.get("incident", "")
        ),

        "location": get_value(
            data,
            "location",
            default=level.get("location", "Unknown Location")
        ),

        "difficulty": get_value(
            data,
            "difficulty",
            default=level.get("difficulty", "Medium")
        ),

        "suspects": safe_list(
            get_value(
                data,
                "suspects",
                default=level.get("suspects", [])
            )
        ),

        "evidence": safe_list(
            get_value(
                data,
                "evidence",
                default=level.get("evidence", [])
            )
        )
    }


# ============================================================
# EVENT DEDUPLICATION
# ============================================================

def event_already_processed(event_id):

    if not event_id:
        return False

    return event_id in st.session_state.event_ids


def remember_event(event_id):

    if not event_id:
        return

    st.session_state.event_ids.append(event_id)

    st.session_state.event_ids = (
        st.session_state.event_ids[-200:]
    )


# ============================================================
# EVIDENCE COLLECTION
# ============================================================

def collect_evidence(evidence_name, event_id=None):

    if not evidence_name:
        return False

    if event_already_processed(event_id):
        return False

    if evidence_name in st.session_state.collected_evidence:
        return False

    result = None

    integration = st.session_state.game_integration

    if integration is not None:

        method = getattr(
            integration,
            "collect_evidence",
            None
        )

        if callable(method):

            result = safe_call(
                method,
                evidence_name
            )

    if result is None:

        result = call_service(
            [
                "collect_evidence",
                "record_evidence",
                "add_evidence"
            ],
            getattr(
                st.session_state.current_case,
                "case_id",
                None
            ),
            evidence_name
        )

    st.session_state.collected_evidence.append(
        evidence_name
    )

    remember_event(event_id)

    return True


# ============================================================
# SUSPECT INTERVIEW
# ============================================================

def interview_suspect(suspect_name, event_id=None):

    if not suspect_name:
        return None

    if event_already_processed(event_id):
        return None

    if suspect_name in st.session_state.interviewed_suspects:
        return None

    result = None

    integration = st.session_state.game_integration

    if integration is not None:

        method = getattr(
            integration,
            "interview_suspect",
            None
        )

        if callable(method):

            result = safe_call(
                method,
                suspect_name
            )

    if result is None:

        result = call_service(
            [
                "interview_suspect",
                "record_interview",
                "conduct_interview"
            ],
            getattr(
                st.session_state.current_case,
                "case_id",
                None
            ),
            suspect_name
        )

    st.session_state.interviewed_suspects.append(
        suspect_name
    )

    remember_event(event_id)

    return result


# ============================================================
# ACCUSATION VERIFICATION
# ============================================================

def verify_accusation(suspect_name):

    if not suspect_name:
        return False

    case_data = get_current_case_data()

    if suspect_name not in case_data.get("suspects", []):
        return False

    integration = st.session_state.game_integration

    result = None

    if integration is not None:

        method = getattr(
            integration,
            "verify_accusation",
            None
        )

        if callable(method):

            result = safe_call(
                method,
                suspect_name,
                st.session_state.collected_evidence
            )

    if result is None:

        result = call_service(
            [
                "verify_solution",
                "verify_accusation",
                "submit_solution"
            ],
            getattr(
                st.session_state.current_case,
                "case_id",
                None
            ),
            suspect_name
        )

    if isinstance(result, dict):

        success = bool(
            result.get(
                "success",
                result.get("correct", False)
            )
        )

    elif isinstance(result, bool):

        success = result

    else:

        # If no verification method exists,
        # do not declare an accusation correct.

        success = False

    st.session_state.last_result = {
        "suspect": suspect_name,
        "success": success,
        "time": datetime.now(timezone.utc).isoformat()
    }

    if success:

        st.session_state.investigation_status = "Completed"

    return success


# ============================================================
# GAME EVENT HANDLER
# ============================================================

def process_game_event(event):

    if not isinstance(event, dict):
        return

    event_type = str(
        event.get(
            "type",
            event.get("event", "")
        )
    ).lower()

    event_id = event.get(
        "event_id",
        event.get("id")
    )

    if event_already_processed(event_id):
        return

    if event_type in [
        "evidence_collected",
        "collect_evidence",
        "evidence"
    ]:

        evidence_name = event.get(
            "evidence",
            event.get(
                "name",
                event.get("clue", "")
            )
        )

        collect_evidence(
            str(evidence_name),
            event_id
        )

    elif event_type in [
        "suspect_interview",
        "interview_suspect",
        "interview"
    ]:

        suspect_name = event.get(
            "suspect",
            event.get("name", "")
        )

        interview_suspect(
            str(suspect_name),
            event_id
        )

    elif event_type in [
        "accusation",
        "submit_accusation"
    ]:

        suspect_name = event.get(
            "suspect",
            event.get("name", "")
        )

        verify_accusation(
            str(suspect_name)
        )


# ============================================================
# STREAMLIT HORROR THEME
# ============================================================

st.markdown("""
<style>

html, body,
[data-testid="stApp"],
[data-testid="stAppViewContainer"] {
    background: #080910 !important;
    color: #e8e5df !important;
}

[data-testid="stHeader"] {
    background: #080910 !important;
}

[data-testid="stToolbar"] {
    visibility: hidden;
}

#MainMenu,
footer {
    visibility: hidden;
}

.block-container {
    max-width: 100% !important;
    padding: 0.35rem 0.45rem 1rem 0.45rem !important;
}

h1, h2, h3 {
    color: #dfb56c !important;
}

.mv-title {
    text-align: center;
    font-size: clamp(27px, 5vw, 42px);
    font-weight: 900;
    letter-spacing: 5px;
    color: #e0b76d;
    text-shadow: 0 0 18px rgba(150, 20, 35, 0.5);
}

.mv-subtitle {
    text-align: center;
    color: #9295a3;
    font-size: 10px;
    letter-spacing: 4px;
    margin-bottom: 12px;
}

.mv-status {
    text-align: center;
    color: #b7a6a0;
    font-size: 11px;
    padding: 8px;
    border-top: 1px solid #38252b;
    border-bottom: 1px solid #38252b;
    margin-bottom: 12px;
}

.stButton > button {
    background: linear-gradient(135deg, #48121b, #171019);
    color: #f1d8a6;
    border: 1px solid #87414a;
    border-radius: 7px;
    min-height: 40px;
    font-weight: 700;
}

.stButton > button:hover {
    border-color: #e1b86d;
    color: white;
}

[data-testid="stExpander"] {
    background: #10121b;
    border: 1px solid #302b35;
    border-radius: 8px;
}

iframe {
    border: 0 !important;
}

@media (max-width: 600px) {

    .block-container {
        padding: 0.2rem !important;
    }

    .mv-title {
        letter-spacing: 3px;
    }

    .mv-subtitle {
        letter-spacing: 2px;
    }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# APPLICATION HEADER
# ============================================================

st.markdown("""
<div class="mv-title">
    🕵️ MYSTERYVERSE
</div>

<div class="mv-subtitle">
    ADVANCED HYBRID MYSTERY INVESTIGATION
</div>
""", unsafe_allow_html=True)


# ============================================================
# LEVEL SELECTION
# ============================================================

if st.session_state.current_case is None:

    st.markdown("### SELECT YOUR MYSTERY")

    level_names = [
        item["case_type"]
        for item in LEVELS
    ]

    selected_name = st.selectbox(
        "Choose Investigation Level",
        level_names,
        key="mv_level_select"
    )

    selected_level = next(
        (
            item for item in LEVELS
            if item["case_type"] == selected_name
        ),
        LEVELS[0]
    )

    st.markdown(
        f"""
        <div class="mv-status">
            LOCATION: {selected_level["location"]}
            &nbsp; | &nbsp;
            DIFFICULTY: {selected_level["difficulty"]}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(selected_level["incident"])

    with st.expander("VIEW SUSPECTS AND CLUES"):

        st.write("**Suspects**")

        for suspect in selected_level["suspects"]:
            st.write("•", suspect)

        st.write("**Possible Evidence**")

        for clue in selected_level["evidence"]:
            st.write("•", clue)

    if st.button(
        "🔴 START INVESTIGATION",
        use_container_width=True
    ):

        case = create_selected_case(selected_level)

        if case is not None:

            st.rerun()

        else:

            st.error(
                "Case could not be created. Check backend status below."
            )


# ============================================================
# ACTIVE INVESTIGATION
# ============================================================

case_data = get_current_case_data()

if st.session_state.current_case is not None:

    st.markdown(
        f"""
        <div class="mv-status">
            ACTIVE CASE: {case_data.get("title", "Mystery")}
            &nbsp; | &nbsp;
            LOCATION: {case_data.get("location", "Unknown")}
            &nbsp; | &nbsp;
            STATUS: {st.session_state.investigation_status}
        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------------
    # 3D GAME COMPONENT
    # --------------------------------------------------------

    st.markdown("### 🕯️ INVESTIGATION ENVIRONMENT")

    if component_error:

        st.error("3D component import failed.")
        st.code(component_error)

    elif mystery_game is None:

        st.error("mystery_game component is unavailable.")

    else:

        try:

            # Keep this call compatible with a component
            # that accepts height only.

            game_event = mystery_game(height=850)

            if isinstance(game_event, dict):

                process_game_event(game_event)

        except Exception as error:

            st.error("3D Game Component Error")
            st.code(str(error))


    # --------------------------------------------------------
    # INVESTIGATION PROGRESS
    # --------------------------------------------------------

    st.markdown("### 🔎 INVESTIGATION PROGRESS")

    total_evidence = len(
        case_data.get("evidence", [])
    )

    collected_count = len(
        st.session_state.collected_evidence
    )

    total_suspects = len(
        case_data.get("suspects", [])
    )

    interviewed_count = len(
        st.session_state.interviewed_suspects
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Evidence",
        f"{collected_count}/{total_evidence}"
    )

    col2.metric(
        "Interviews",
        f"{interviewed_count}/{total_suspects}"
    )

    col3.metric(
        "Status",
        st.session_state.investigation_status
    )


    # --------------------------------------------------------
    # MANUAL EVIDENCE COLLECTION
    # --------------------------------------------------------

    with st.expander("📁 EVIDENCE INVENTORY", expanded=True):

        available_evidence = [
            item
            for item in case_data.get("evidence", [])
            if item not in st.session_state.collected_evidence
        ]

        if available_evidence:

            evidence_choice = st.selectbox(
                "Select discovered evidence",
                available_evidence,
                key="mv_evidence_select"
            )

            if st.button(
                "COLLECT EVIDENCE",
                use_container_width=True
            ):

                collect_evidence(evidence_choice)

                st.success(
                    f"Evidence collected: {evidence_choice}"
                )

                st.rerun()

        else:

            st.info("All listed evidence has been collected.")

        st.write("**Collected Evidence**")

        if st.session_state.collected_evidence:

            for item in st.session_state.collected_evidence:
                st.write("✅", item)

        else:

            st.caption("No evidence collected yet.")


    # --------------------------------------------------------
    # SUSPECT INTERVIEWS
    # --------------------------------------------------------

    with st.expander("🗣️ SUSPECT INTERROGATION"):

        available_suspects = [
            item
            for item in case_data.get("suspects", [])
            if item not in st.session_state.interviewed_suspects
        ]

        if available_suspects:

            suspect_choice = st.selectbox(
                "Choose suspect",
                available_suspects,
                key="mv_suspect_select"
            )

            if st.button(
                "START INTERVIEW",
                use_container_width=True
            ):

                response = interview_suspect(
                    suspect_choice
                )

                st.session_state.last_interview = {
                    "suspect": suspect_choice,
                    "response": response
                }

                st.rerun()

        else:

            st.info("All listed suspects have been interviewed.")

        st.write("**Interviewed Suspects**")

        for item in st.session_state.interviewed_suspects:
            st.write("🗣️", item)

        interview_data = st.session_state.get(
            "last_interview"
        )

        if interview_data:

            st.write(
                "**Latest Interview:**",
                interview_data["suspect"]
            )

            if interview_data["response"] is not None:
                st.write(interview_data["response"])


    # --------------------------------------------------------
    # FINAL ACCUSATION
    # --------------------------------------------------------

    with st.expander("⚖️ FINAL ACCUSATION"):

        suspects = case_data.get("suspects", [])

        if suspects:

            accused = st.selectbox(
                "Who do you accuse?",
                suspects,
                key="mv_accused_suspect"
            )

            st.caption(
                "Review your collected evidence before submitting."
            )

            if st.button(
                "SUBMIT FINAL ACCUSATION",
                use_container_width=True
            ):

                if not st.session_state.collected_evidence:

                            st.warning("पहले कुछ Evidence collect करो।")

                else:
                    st.session_state.last_result = verify_accusation(
                        selected_suspect
                    )

                    if st.session_state.last_result.get("success"):
                        st.success("CASE SOLVED! सही आरोपी पकड़ा गया।")
                        st.balloons()
                    else:
                        st.error(
                            st.session_state.last_result.get(
                                "message",
                                "गलत आरोप! Investigation जारी रखो।"
                            )
                        )

        st.divider()

        # INVESTIGATION SUMMARY
        st.subheader("INVESTIGATION SUMMARY")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Evidence Collected",
                len(st.session_state.collected_evidence)
            )

        with col2:
            st.metric(
                "Suspects Interviewed",
                len(st.session_state.interviewed_suspects)
            )

        with col3:
            st.metric(
                "Investigation Status",
                st.session_state.investigation_status
            )

        st.divider()

        # RESET INVESTIGATION
        if st.button(
            "RESET INVESTIGATION",
            use_container_width=True
        ):
            st.session_state.current_case = None
            st.session_state.selected_level = None
            st.session_state.collected_evidence = []
            st.session_state.interviewed_suspects = []
            st.session_state.last_result = None
            st.session_state.investigation_status = "Not Started"

            st.rerun()

# -----------------------------------------
# FOOTER
# -----------------------------------------

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
        color:#777;
        border-top:1px solid #333;
        margin-top:30px;
    ">
        <h3 style="color:#b32626;">MYSTERYVERSE</h3>
        Advanced Horror Mystery Game
        <br>
        Investigate • Discover • Solve
    </div>
    """,
    unsafe_allow_html=True
)       
 