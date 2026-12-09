
# ============================================================
# MYSTERYVERSE — 3D GAME COMPONENT
# Complete Streamlit Frontend Loader
# ============================================================

from pathlib import Path
import json
import re

import streamlit.components.v1 as components


# ------------------------------------------------------------
# PATH CONFIGURATION
# ------------------------------------------------------------

BASE_DIR = Path(__file__).parent.resolve()

FRONTEND_DIR = BASE_DIR / "frontend"

HTML_FILE = FRONTEND_DIR / "index.html"

ROOM_FILE = FRONTEND_DIR / "room_system.js"


# ------------------------------------------------------------
# COMPONENT HTML LOADER
# ------------------------------------------------------------

def load_game_html(case_data=None):

    # Check frontend folder
    if not FRONTEND_DIR.exists():
        raise FileNotFoundError(
            "MYSTERYVERSE frontend folder not found."
        )

    # Check index.html
    if not HTML_FILE.exists():
        raise FileNotFoundError(
            "frontend/index.html file not found."
        )

    # Read HTML
    html = HTML_FILE.read_text(
        encoding="utf-8"
    )

    # --------------------------------------------------------
    # EMBED ROOM SYSTEM
    # --------------------------------------------------------

    if ROOM_FILE.exists():

        room_code = ROOM_FILE.read_text(
            encoding="utf-8"
        )

        room_script = (
            "<script>\n"
            + room_code
            + "\n</script>"
        )

        html = re.sub(
            r'<script\s+src=["\']room_system\.js["\']\s*>\s*</script>',
            lambda match: room_script,
            html,
            flags=re.IGNORECASE
        )

    # --------------------------------------------------------
    # PREPARE CASE DATA
    # --------------------------------------------------------

    if case_data is None:
        case_data = {}

    try:
        case_json = json.dumps(
            case_data,
            ensure_ascii=False,
            default=str
        )
    except (TypeError, ValueError):
        case_json = "{}"

    # --------------------------------------------------------
    # INJECT CASE DATA INTO HTML
    # --------------------------------------------------------

    injection = """
    <script>
    window.MYSTERYVERSE_CASE_DATA = CASE_DATA_PLACEHOLDER;
    window.MYSTERYVERSE_STREAMLIT = true;
    </script>
    """.replace(
        "CASE_DATA_PLACEHOLDER",
        case_json
    )

    if re.search(
        r'<head[^>]*>',
        html,
        flags=re.IGNORECASE
    ):

        html = re.sub(
            r'(<head[^>]*>)',
            lambda match: (
                match.group(1)
                + "\n"
                + injection
            ),
            html,
            count=1,
            flags=re.IGNORECASE
        )

    else:

        html = injection + html

    return html


# ------------------------------------------------------------
# MAIN GAME COMPONENT
# ------------------------------------------------------------

def mystery_game(
    case_data=None,
    height=850,
    key=None
):

    html = load_game_html(
        case_data=case_data
    )

    components.html(
        html,
        height=height,
        scrolling=False
    )


# ------------------------------------------------------------
# FRONTEND STATUS
# ------------------------------------------------------------

def get_frontend_status():

    return {
        "frontend_folder": FRONTEND_DIR.exists(),

        "index_html": HTML_FILE.exists(),

        "room_system": ROOM_FILE.exists(),

        "frontend_ready": (
            FRONTEND_DIR.exists()
            and HTML_FILE.exists()
        )
    }


# ------------------------------------------------------------
# FRONTEND VALIDATION
# ------------------------------------------------------------

def validate_frontend():

    status = get_frontend_status()

    errors = []

    if not status["frontend_folder"]:
        errors.append(
            "Frontend folder is missing."
        )

    if not status["index_html"]:
        errors.append(
            "index.html is missing."
        )

    if not status["room_system"]:
        errors.append(
            "room_system.js is missing."
        )

    return {
        "valid": len(errors) == 0,
        "status": status,
        "errors": errors
    }


# ============================================================
# END OF MYSTERYVERSE COMPONENT
# ============================================================
