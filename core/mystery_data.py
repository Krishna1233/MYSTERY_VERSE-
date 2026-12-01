
# ============================================================
# MYSTERYVERSE - MYSTERY BLUEPRINT DATABASE
# Original Mystery Case Templates
# ============================================================

MYSTERY_BLUEPRINTS = [

    # --------------------------------------------------------
    # 1. THE MISSING ARTIFACT
    # --------------------------------------------------------

    {
        "case_type": "The Missing Artifact",
        "location": "Forgotten Museum",
        "incident": "An ancient artifact has disappeared from a secured museum display.",

        "suspects": [
            "The Curator",
            "The Security Officer",
            "The Researcher"
        ],

        "culprit": "The Researcher",

        "evidence": [
            "Researcher's fingerprints were found near the display.",
            "Museum records show an unauthorized late-night entry.",
            "A hidden transport receipt connects the researcher to the artifact."
        ],

        "solution": (
            "The Researcher stole the artifact using unauthorized "
            "museum access and arranged its transportation."
        )
    },

    # --------------------------------------------------------
    # 2. THE LOCKED ROOM
    # --------------------------------------------------------

    {
        "case_type": "The Locked Room",
        "location": "Abandoned Mansion",
        "incident": "A valuable historical document vanished from a locked room.",

        "suspects": [
            "The Caretaker",
            "The Journalist",
            "The Businessman"
        ],

        "culprit": "The Caretaker",

        "evidence": [
            "A duplicate room key is missing.",
            "Footprints lead toward the caretaker's quarters.",
            "A hidden key was discovered in the caretaker's drawer."
        ],

        "solution": (
            "The Caretaker used the duplicate key to enter the "
            "locked room and steal the historical document."
        )
    },

    # --------------------------------------------------------
    # 3. THE MIDNIGHT TRAIN
    # --------------------------------------------------------

    {
        "case_type": "The Midnight Train",
        "location": "Old Railway Station",
        "incident": "A passenger's confidential briefcase disappeared during a midnight journey.",

        "suspects": [
            "The Train Conductor",
            "The Passenger",
            "The Station Manager"
        ],

        "culprit": "The Train Conductor",

        "evidence": [
            "The conductor's access card opened the restricted compartment.",
            "A witness reported seeing the conductor near the empty seat.",
            "A missing baggage record was edited using the conductor's credentials."
        ],

        "solution": (
            "The Train Conductor used restricted compartment access "
            "and altered the baggage record to conceal the theft."
        )
    },

    # --------------------------------------------------------
    # 4. THE HIDDEN LABORATORY
    # --------------------------------------------------------

    {
        "case_type": "The Hidden Laboratory",
        "location": "Underground Research Facility",
        "incident": "A confidential scientific experiment disappeared from the laboratory.",

        "suspects": [
            "The Lead Scientist",
            "The Laboratory Assistant",
            "The Security Guard"
        ],

        "culprit": "The Laboratory Assistant",

        "evidence": [
            "The assistant's access code was used after working hours.",
            "A damaged laboratory storage seal was discovered.",
            "A copied experiment log was found in the assistant's locker."
        ],

        "solution": (
            "The Laboratory Assistant accessed the restricted storage "
            "area and copied the confidential experiment records."
        )
    },

    # --------------------------------------------------------
    # 5. THE VANISHING PAINTING
    # --------------------------------------------------------

    {
        "case_type": "The Vanishing Painting",
        "location": "Royal Art Gallery",
        "incident": "A rare painting disappeared during a private exhibition.",

        "suspects": [
            "The Art Dealer",
            "The Gallery Manager",
            "The Restoration Expert"
        ],

        "culprit": "The Restoration Expert",

        "evidence": [
            "Restoration tools were found near the empty frame.",
            "A gallery maintenance record was altered.",
            "A storage receipt was issued under the restoration expert's name."
        ],

        "solution": (
            "The Restoration Expert used authorized maintenance access "
            "to remove the painting and conceal it in storage."
        )
    },

    # --------------------------------------------------------
    # 6. THE MOUNTAIN DISAPPEARANCE
    # --------------------------------------------------------

    {
        "case_type": "The Mountain Disappearance",
        "location": "Mountain Guest House",
        "incident": "A traveler's diary and personal belongings disappeared overnight.",

        "suspects": [
            "The Guest House Owner",
            "The Tourist Guide",
            "The Receptionist"
        ],

        "culprit": "The Receptionist",

        "evidence": [
            "The reception key register shows an unusual entry.",
            "A torn diary page was found behind the reception desk.",
            "A guest reported seeing the receptionist entering the room late at night."
        ],

        "solution": (
            "The Receptionist entered the room using the registered "
            "master key and removed the diary."
        )
    },

    # --------------------------------------------------------
    # 7. THE SILENT LIBRARY
    # --------------------------------------------------------

    {
        "case_type": "The Silent Library",
        "location": "Ancient City Library",
        "incident": "A rare manuscript vanished from a restricted archive.",

        "suspects": [
            "The Librarian",
            "The History Professor",
            "The Library Assistant"
        ],

        "culprit": "The History Professor",

        "evidence": [
            "The professor requested archive access shortly before closing.",
            "A handwritten archive reference was found in the professor's notebook.",
            "An unusual package was recorded leaving the library."
        ],

        "solution": (
            "The History Professor used authorized archive access "
            "to remove the rare manuscript and conceal it in a package."
        )
    },

    # --------------------------------------------------------
    # 8. THE CORPORATE SECRET
    # --------------------------------------------------------

    {
        "case_type": "The Corporate Secret",
        "location": "Glass Tower Office",
        "incident": "A confidential business proposal disappeared before an important meeting.",

        "suspects": [
            "The Company Director",
            "The Personal Assistant",
            "The IT Manager"
        ],

        "culprit": "The Personal Assistant",

        "evidence": [
            "The assistant accessed the document storage account.",
            "A deleted file recovery record shows unusual activity.",
            "A printed copy was discovered in the assistant's personal folder."
        ],

        "solution": (
            "The Personal Assistant accessed the confidential document "
            "and secretly copied it before the meeting."
        )
    },

    # --------------------------------------------------------
    # 9. THE DESERTED LIGHTHOUSE
    # --------------------------------------------------------

    {
        "case_type": "The Deserted Lighthouse",
        "location": "Coastal Lighthouse",
        "incident": "The lighthouse's emergency signal system was mysteriously disabled.",

        "suspects": [
            "The Lighthouse Keeper",
            "The Maintenance Engineer",
            "The Visiting Sailor"
        ],

        "culprit": "The Maintenance Engineer",

        "evidence": [
            "The control panel was opened using an engineer's maintenance key.",
            "A replacement circuit component was missing.",
            "The maintenance log contained an unexplained late-night entry."
        ],

        "solution": (
            "The Maintenance Engineer deliberately disabled the emergency "
            "signal system by interfering with the control panel."
        )
    },

    # --------------------------------------------------------
    # 10. THE FORGOTTEN PHOTOGRAPH
    # --------------------------------------------------------

    {
        "case_type": "The Forgotten Photograph",
        "location": "Historic Photography Studio",
        "incident": "A photograph containing an important historical secret disappeared.",

        "suspects": [
            "The Photographer",
            "The Studio Owner",
            "The Collector"
        ],

        "culprit": "The Studio Owner",

        "evidence": [
            "The studio inventory showed an unexplained missing photograph.",
            "A storage cabinet was opened using the owner's private key.",
            "A duplicate photograph was found among the owner's personal records."
        ],

        "solution": (
            "The Studio Owner removed the original photograph using "
            "the private storage key and kept a duplicate for reference."
        )
    }

]


# ============================================================
# BLUEPRINT DATABASE UTILITIES
# ============================================================

def get_all_blueprints():

    return [dict(item) for item in MYSTERY_BLUEPRINTS]


def get_blueprint_count():

    return len(MYSTERY_BLUEPRINTS)


def get_blueprint_by_type(case_type):

    for blueprint in MYSTERY_BLUEPRINTS:

        if blueprint["case_type"] == case_type:
            return dict(blueprint)

    return None


def validate_blueprints():

    required_fields = [
        "case_type",
        "location",
        "incident",
        "suspects",
        "culprit",
        "evidence",
        "solution"
    ]

    for index, blueprint in enumerate(MYSTERY_BLUEPRINTS):

        for field in required_fields:

            if field not in blueprint:
                raise ValueError(
                    f"Blueprint {index + 1}: Missing {field}"
                )

        if blueprint["culprit"] not in blueprint["suspects"]:
            raise ValueError(
                f"Blueprint {index + 1}: Culprit must be a suspect."
            )

        if len(blueprint["suspects"]) < 2:
            raise ValueError(
                f"Blueprint {index + 1}: Not enough suspects."
            )

        if len(blueprint["evidence"]) < 2:
            raise ValueError(
                f"Blueprint {index + 1}: Not enough evidence."
            )

    return True


# ============================================================
# END OF MYSTERY BLUEPRINT DATABASE
# ============================================================
