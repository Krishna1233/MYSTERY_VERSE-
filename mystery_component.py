
from pathlib import Path
import re
import streamlit.components.v1 as components


BASE_DIR = Path(__file__).parent.resolve()
FRONTEND_DIR = BASE_DIR / "frontend"

HTML_FILE = FRONTEND_DIR / "index.html"
ROOM_FILE = FRONTEND_DIR / "room_system.js"


def load_game_html():

    if not HTML_FILE.exists():
        raise FileNotFoundError(
            "frontend/index.html file not found."
        )

    html = HTML_FILE.read_text(encoding="utf-8")

    # Load room system directly into HTML.
    # This allows the standalone game to work inside Streamlit.

    if ROOM_FILE.exists():

        room_code = ROOM_FILE.read_text(encoding="utf-8")

        html = re.sub(
            r'<script\s+src=["\']room_system\.js["\']\s*>\s*</script>',
            lambda match: (
                "<script>\n"
                + room_code
                + "\n</script>"
            ),
            html,
            flags=re.IGNORECASE
        )

    return html


def mystery_game(height=850):

    html = load_game_html()

    components.html(
        html,
        height=height,
        scrolling=False
    )


def get_frontend_status():

    return {
        "frontend_folder": FRONTEND_DIR.exists(),
        "index_html": HTML_FILE.exists(),
        "room_system": ROOM_FILE.exists()
    }
