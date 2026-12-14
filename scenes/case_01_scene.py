
import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
import matplotlib.pyplot as plt
import io
import textwrap


# ============================================================
# MYSTERYVERSE - CASE 01
# THE FORGOTTEN MUSEUM
# ============================================================

CASE_ID = "CASE-01"

CASE_DATA = {
    "title": "The Forgotten Museum",
    "subtitle": "The Mystery of the Missing Artifact",
    "location": "National Heritage Museum",
    "difficulty": "Medium",
    "status": "Investigation Active",
    "description": (
        "A rare ancient artifact has disappeared from a secured "
        "museum exhibition. The display case remains locked, "
        "the security system shows no forced entry, and the "
        "museum staff insist that nobody entered the gallery "
        "after closing time.\n\n"
        "Something does not add up. Investigate the gallery, "
        "examine suspicious objects and uncover the hidden truth."
    )
}


# ============================================================
# SESSION STATE
# ============================================================

def initialize_case_01():

    defaults = {
        "evidence_locker": [],
        "case01_inspected": [],
        "case01_visual_found": False,
        "case01_puzzle_solved": False,
        "case01_puzzle_attempts": 0,
        "case01_scene_open": True,
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


# ============================================================
# AUTOMATIC EVIDENCE SAVING
# ============================================================

def save_evidence(evidence_id, name, description, source):

    locker = st.session_state["evidence_locker"]

    existing = [
        item.get("id")
        for item in locker
        if isinstance(item, dict)
    ]

    if evidence_id not in existing:

        locker.append({
            "id": evidence_id,
            "case_id": CASE_ID,
            "name": name,
            "description": description,
            "source": source,
            "type": "Evidence",
            "collected": True,
        })

    st.session_state["evidence_locker"] = locker


def evidence_found(evidence_id):

    return any(
        isinstance(item, dict)
        and item.get("id") == evidence_id
        for item in st.session_state["evidence_locker"]
    )


# ============================================================
# CASE OBJECTS
# ============================================================

INSPECTABLE_OBJECTS = [

    {
        "id": "C01-E01",
        "name": "Ancient Display Pedestal",
        "icon": "🏺",
        "description": (
            "The central display pedestal is empty. "
            "A thin layer of dust surrounds the mounting "
            "points. However, one corner appears recently cleaned."
        ),
        "evidence": (
            "Fresh cleaning marks indicate that the artifact "
            "was removed carefully rather than stolen by force."
        ),
    },

    {
        "id": "C01-E02",
        "name": "Security Control Panel",
        "icon": "🖥️",
        "description": (
            "The electronic security panel appears operational. "
            "The system records an authorized maintenance access "
            "event in its activity history."
        ),
        "evidence": (
            "An authorized maintenance access record exists "
            "despite the museum being officially closed."
        ),
    },

    {
        "id": "C01-E03",
        "name": "Curator's Work Desk",
        "icon": "📁",
        "description": (
            "Several documents are scattered across the desk. "
            "A visitor register and an old conservation note "
            "are partially hidden underneath a folder."
        ),
        "evidence": (
            "A conservation document contains a reference "
            "to the artifact's original accession record."
        ),
    },

    {
        "id": "C01-E04",
        "name": "Northern Gallery Window",
        "icon": "🪟",
        "description": (
            "The northern window is closed. There are no "
            "obvious signs of forced entry. A faint mark "
            "is visible near the window frame."
        ),
        "evidence": (
            "The window frame has no damage, making an "
            "outside break-in less likely."
        ),
    },
]


# ============================================================
# VISUAL CLUE GENERATOR
# ============================================================

def create_visual_clue():

    image = Image.new(
        "RGB",
        (900, 540),
        (222, 214, 190)
    )

    draw = ImageDraw.Draw(image)

    # Document background

    draw.rectangle(
        (35, 30, 865, 510),
        fill=(235, 226, 202),
        outline=(90, 75, 55),
        width=4
    )

    # Header

    draw.text(
        (75, 65),
        "MUSEUM CONSERVATION RECORD",
        fill=(55, 48, 38)
    )

    draw.line(
        (75, 110, 820, 110),
        fill=(100, 85, 65),
        width=3
    )

    # Visible document text

    lines = [
        "ARCHIVE REFERENCE: MUSEUM-1947",
        "ARTIFACT: ANCIENT GOLDEN RELIC",
        "EXHIBITION: NORTHERN GALLERY",
        "ACCESS LEVEL: AUTHORIZED PERSONNEL",
        "",
        "The original accession reference must be",
        "verified before releasing the archive lock.",
        "",
        "Additional information recorded under",
        "invisible conservation ink."
    ]

    y = 145

    for line in lines:

        draw.text(
            (85, y),
            line,
            fill=(75, 65, 50)
        )

        y += 32

    # Hidden UV message

    draw.text(
        (120, 455),
        "ARCHIVE CODE: 1846",
        fill=(211, 207, 190)
    )

    return image


# ============================================================
# PLAYER VISUAL INVESTIGATION TOOL
# ============================================================

def render_visual_scanner():

    st.markdown("### 🔬 Conservation Document Scanner")

    st.write(
        "A suspicious document was discovered on the "
        "curator's desk. Use investigation tools to reveal "
        "information hidden in the paper."
    )

    original = create_visual_clue()

    tool = st.selectbox(
        "Select Investigation Tool",
        [
            "Normal View",
            "UV Light Filter",
            "High Contrast Scanner",
            "Zoom Scanner"
        ],
        key="case01_visual_tool"
    )

    if tool == "Normal View":

        processed = original

    elif tool == "UV Light Filter":

        processed = ImageOps.grayscale(original)

        processed = ImageEnhance.Contrast(
            processed
        ).enhance(4.0)

        processed = ImageOps.colorize(
            processed,
            black=(20, 12, 65),
            white=(160, 235, 255)
        )

        st.info(
            "UV mode activated. Invisible conservation ink "
            "is now visible."
        )

    elif tool == "High Contrast Scanner":

        processed = ImageOps.grayscale(original)

        processed = ImageEnhance.Contrast(
            processed
        ).enhance(5.0)

        processed = ImageEnhance.Sharpness(
            processed
        ).enhance(3.0)

    else:

        processed = original.crop(
            (80, 410, 550, 500)
        )

        processed = processed.resize(
            (940, 180)
        )

        processed = ImageEnhance.Contrast(
            processed
        ).enhance(4.0)

    # Matplotlib visualization

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.imshow(processed)

    ax.set_title(
        "MYSTERYVERSE - FORENSIC SCANNER",
        fontsize=13
    )

    ax.axis("off")

    fig.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    if tool == "UV Light Filter":

        if st.button(
            "🔍 Record UV Discovery",
            key="case01_record_uv",
            use_container_width=True
        ):

            save_evidence(
                "C01-E05",
                "Hidden Conservation Code",
                "UV scanning revealed the hidden archive "
                "reference code 1846.",
                "Conservation Document Scanner"
            )

            st.session_state["case01_visual_found"] = True

            st.success(
                "Evidence successfully saved to Evidence Locker!"
            )

    elif tool == "Zoom Scanner":

        st.caption(
            "Zoom inspection helps identify document markings."
        )


# ============================================================
# PUZZLE / SECURITY CODE
# ============================================================

def render_archive_puzzle():

    st.markdown("### 🔐 Restricted Archive Terminal")

    st.write(
        "The curator's archive contains restricted "
        "information. The terminal requires a four-digit "
        "access code."
    )

    st.markdown(
        """
        **Investigation notes:**

        - The conservation record contains a hidden reference.
        - The archive system requires the original accession code.
        - The UV scanner may reveal the missing information.
        """
    )

    if not st.session_state["case01_puzzle_solved"]:

        with st.form("case01_archive_form"):

            answer = st.text_input(
                "Enter Four-Digit Security Code",
                max_chars=4,
                placeholder="Enter code..."
            )

            submitted = st.form_submit_button(
                "UNLOCK ARCHIVE",
                use_container_width=True
            )

            if submitted:

                st.session_state[
                    "case01_puzzle_attempts"
                ] += 1

                if answer.strip() == "1846":

                    st.session_state[
                        "case01_puzzle_solved"
                    ] = True

                    save_evidence(
                        "C01-E06",
                        "Archive Access Record",
                        "The correct archive code was entered. "
                        "The terminal confirms that the artifact "
                        "was accessed using an authorized account.",
                        "Restricted Archive Terminal"
                    )

                    st.success(
                        "ACCESS GRANTED! Archive evidence recovered."
                    )

                    st.rerun()

                else:

                    st.error(
                        "Incorrect code. The archive remains locked."
                    )

    else:

        st.success("🔓 Archive Successfully Unlocked")

        st.write(
            "The terminal reveals an authorized archive access "
            "record connected to the missing artifact."
        )

        st.info(
            "New evidence has been added to your Evidence Locker."
        )


# ============================================================
# ROOM INTRODUCTION
# ============================================================

def render_room_introduction():

    st.markdown("## 🏛️ Investigation Location")

    st.markdown(
        """
        **Northern Exhibition Gallery**

        The gallery is unusually quiet. An empty display
        pedestal stands beneath the exhibition lights.

        A security terminal is still running, documents
        remain scattered across the curator's desk, and
        the northern window appears undisturbed.

        Every object may contain a piece of the mystery.
        """
    )

    st.divider()


# ============================================================
# INSPECTABLE OBJECT INTERFACE
# ============================================================

def render_inspectable_objects():

    st.markdown("## 🔎 Inspect the Gallery")

    st.caption(
        "Select an object to investigate and collect evidence."
    )

    for index, obj in enumerate(INSPECTABLE_OBJECTS):

        collected = evidence_found(obj["id"])

        with st.expander(
            f'{obj["icon"]}  {obj["name"]} '
            f'{"✓ Collected" if collected else "• Not Investigated"}',
            expanded=False
        ):

            st.write(obj["description"])

            st.markdown("**Investigation Finding**")

            st.write(obj["evidence"])

            if not collected:

                if st.button(
                    "Collect Evidence",
                    key=f'case01_inspect_{obj["id"]}',
                    use_container_width=True
                ):

                    save_evidence(
                        obj["id"],
                        obj["name"],
                        obj["evidence"],
                        "Northern Exhibition Gallery"
                    )

                    if obj["id"] not in st.session_state[
                        "case01_inspected"
                    ]:

                        st.session_state[
                            "case01_inspected"
                        ].append(obj["id"])

                    st.success("Evidence collected!")

                    st.rerun()

            else:

                st.success("Evidence saved in Evidence Locker.")


# ============================================================
# EVIDENCE LOCKER DISPLAY
# ============================================================

def render_case_evidence():

    st.markdown("## 📂 Evidence Locker")

    case_evidence = [
        item
        for item in st.session_state["evidence_locker"]
        if isinstance(item, dict)
        and item.get("case_id") == CASE_ID
    ]

    st.metric(
        "Evidence Recovered",
        len(case_evidence)
    )

    if not case_evidence:

        st.info(
            "No evidence collected yet. Investigate the gallery."
        )

    else:

        for item in case_evidence:

            with st.container(border=True):

                st.markdown(
                    f'**{item.get("name", "Unknown Evidence")}**'
                )

                st.caption(
                    item.get("source", "Unknown Source")
                )

                st.write(
                    item.get("description", "")
                )


# ============================================================
# MAIN CASE SCENE
# ============================================================

def render_case_01_scene():

    initialize_case_01()

    # CASE HEADER

    st.markdown(
        """
        <style>
        .mv-case-title {
            font-size: 29px;
            font-weight: 800;
            line-height: 1.25;
            margin: 0 0 9px 0;
        }

        .mv-case-subtitle {
            font-size: 15px;
            opacity: 0.8;
            margin-bottom: 14px;
        }

        .mv-case-tag {
            display: inline-block;
            padding: 6px 12px;
            border-radius: 7px;
            background: #263b51;
            color: white;
            font-size: 12px;
            margin-bottom: 14px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="mv-case-title">'
        f'{CASE_DATA["title"]}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="mv-case-subtitle">'
        f'{CASE_DATA["subtitle"]}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<span class="mv-case-tag">'
        f'CASE 01 | {CASE_DATA["difficulty"]} | '
        f'{CASE_DATA["status"]}</span>',
        unsafe_allow_html=True
    )

    # ACTION BUTTON WITH CLEAN SPACING

    if st.button(
        "▶ START INVESTIGATION",
        key="case01_start_button",
        use_container_width=True
    ):

        st.session_state["case01_scene_open"] = True

    st.divider()

    if not st.session_state["case01_scene_open"]:
        return

    # CASE INFORMATION

    with st.container(border=True):

        st.markdown("### 📜 Case Briefing")

        st.write(CASE_DATA["description"])

        st.caption(
            f'Location: {CASE_DATA["location"]}'
        )

    # INVESTIGATION ROOM

    render_room_introduction()

    render_inspectable_objects()

    st.divider()

    # VISUAL CLUE

    render_visual_scanner()

    st.divider()

    # PUZZLE

    render_archive_puzzle()

    st.divider()

    # EVIDENCE

    render_case_evidence()

    st.divider()

    # PROGRESS

    total = 6

    collected = len([
        item
        for item in st.session_state["evidence_locker"]
        if isinstance(item, dict)
        and item.get("case_id") == CASE_ID
    ])

    progress = min(collected / total, 1.0)

    st.markdown("## 📊 Investigation Progress")

    st.progress(progress)

    st.write(
        f"Evidence recovered: {collected}/{total}"
    )

    if collected == total:

        st.success(
            "All Case 01 evidence has been recovered. "
            "The investigation is ready for final analysis."
        )


# ============================================================
# STANDALONE EXECUTION
# ============================================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="MYSTERYVERSE - Case 01",
        page_icon="🏛️",
        layout="wide"
    )

    render_case_01_scene()

