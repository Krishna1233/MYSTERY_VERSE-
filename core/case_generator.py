
import random
import uuid

from core.mystery_engine import MysteryCase


class CaseGenerator:

    def __init__(self):
        self.locations = [
            "Abandoned Mansion",
            "Old Railway Station",
            "Hidden Laboratory",
            "Forgotten Museum",
            "Mountain Guest House"
        ]

        self.incidents = [
            "A mysterious disappearance",
            "A locked-room mystery",
            "A stolen ancient artifact",
            "An unexplained midnight incident",
            "A secret document vanished"
        ]

        self.suspect_names = [
            "The Caretaker",
            "The Researcher",
            "The Journalist",
            "The Businessman",
            "The Security Officer"
        ]

    def generate_case(self):

        location = random.choice(self.locations)
        incident = random.choice(self.incidents)

        suspects = random.sample(
            self.suspect_names, 3
        )

        evidence = [
            "An unexplained footprint",
            "A damaged security recording",
            "An unusual handwritten note"
        ]

        return MysteryCase(
            case_id=str(uuid.uuid4()),
            title=incident,
            description=(
                f"A strange incident has occurred "
                f"at {location}. Investigate the "
                f"available evidence and uncover "
                f"the hidden truth."
            ),
            location=location,
            suspects=suspects,
            evidence=evidence,
            solution=None
        )
