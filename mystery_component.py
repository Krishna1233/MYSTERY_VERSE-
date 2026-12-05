
from pathlib import Path
import streamlit.components.v1 as components

_COMPONENT_DIR = Path(__file__).parent / "frontend"

mystery_game = components.declare_component(
    "mysteryverse_game",
    path=str(_COMPONENT_DIR)
)
