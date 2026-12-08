
from pathlib import Path
import streamlit.components.v1 as components

_COMPONENT_DIR = Path(__file__).parent.resolve() / "frontend"

if not (_COMPONENT_DIR / "index.html").exists():
    raise FileNotFoundError(
        f"Component frontend not found: {_COMPONENT_DIR}"
    )

mystery_game = components.declare_component(
    "mysteryverse_game",
    path=str(_COMPONENT_DIR)
)

