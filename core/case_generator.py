
import random
import uuid

from core.mystery_engine import MysteryCase


class CaseGenerator:

    def __init__(self, seed=None):

        self.rng = random.Random(seed)

        self.case_templates = [
            {
                "incident": "A mysterious disappearance",
                "location": "Abandoned Mansion",
                "motive": "A hidden family secret",
                "clues": [
                    "A broken pocket watch",
                    "A mysterious handwritten letter",
                    "Footprints near a locked door"
                ]
            },
            {
                "incident": "A locked-room mystery",
                "location": "Old Railway Station",
                "motive": "A secret financial transaction",
                "clues": [
                    "A damaged station clock",
                    "An unidentified ticket",
                    "A suspicious security recording"
                ]
            },
            {
                "incident": "A stolen ancient artifact",
                "location": "Forgotten Museum",
                "motive": "An attempt to sell a rare artifact",
                "clues": [
                    "A broken display case",
                    "A pair of unusual gloves",
                    "A mysterious storage receipt"
                ]
            },
            {
                "incident": "An unexplained midnight incident",
                "location": "Mountain Guest House",
                "motive": "A personal revenge",
                "clues": [
                    "A half-burned photograph",
                    "A missing room key",
                    "An unusual chemical trace"
                ]
            },
            {
                "incident": "A secret document vanished",
                "location": "Hidden Laboratory",
                "motive": "Concealing an experimental discovery",
                "clues": [
                    "A deleted research entry",
                    "A damaged access card",
                    "An encrypted notebook"
                ]
            }
        ]

        self.suspect_profiles = [
            {
                "name": "The Caretaker",
                "role": "Building caretaker"
            },
            {
                "name": "The Researcher",
                "role": "Scientific researcher"
            },
            {
                "name": "The Journalist",
                "role": "Investigative journalist"
            },
            {
                "name": "The Businessman",
                "role": "Business investor"
            },
            {
                "name": "The Security Officer",
                "role": "Security professional"
            },
            {
                "name": "The Curator",
                "role": "Museum curator"
            },
            {
                "name": "The Assistant",
                "role": "Personal assistant"
            }
        ]

        self.difficulty_levels = [
            "Easy",
            "Medium",
            "Hard"
        ]

    def generate_case(self, difficulty=None):

        template = self.rng.choice(
            self.case_templates
        )

        selected_suspects = self.rng.sample(
            self.suspect_profiles,
            3
        )

        culprit = self.rng.choice(
            selected_suspects
        )

        difficulty = difficulty or self.rng.choice(
            self.difficulty_levels
        )

        if difficulty not in self.difficulty_levels:
            raise ValueError(
                "Difficulty must be Easy, Medium or Hard."
            )

        evidence = list(template["clues"])

        self.rng.shuffle(evidence)

        case_id = str(uuid.uuid4())

        title = template["incident"]

        description = (
            f"A mysterious incident has occurred at "
            f"{template['location']}. "
            f"There are several possible suspects. "
            f"The investigation may reveal a hidden motive. "
            f"Difficulty: {difficulty}. "
            f"Examine the evidence carefully to uncover the truth."
        )

        solution = (
            f"The responsible person is {culprit['name']}. "
            f"The underlying motive is {template['motive']}."
        )

        mystery_case = MysteryCase(
            case_id=case_id,
            title=title,
            description=description,
            location=template["location"],
            suspects=[
                suspect["name"]
                for suspect in selected_suspects
            ],
            evidence=evidence,
            solution=solution
        )

        self.validate_case(mystery_case)

        return mystery_case

    def validate_case(self, mystery_case):

        if not isinstance(mystery_case, MysteryCase):
            raise TypeError(
                "Expected a MysteryCase object."
            )

        if not mystery_case.case_id:
            raise ValueError("Case ID cannot be empty.")

        if not mystery_case.title:
            raise ValueError("Case title cannot be empty.")

        if not mystery_case.location:
            raise ValueError("Case location cannot be empty.")

        if len(mystery_case.suspects) < 2:
            raise ValueError(
                "A mystery requires at least two suspects."
            )

        if len(mystery_case.evidence) < 2:
            raise ValueError(
                "A mystery requires at least two evidence items."
            )

        if not mystery_case.solution:
            raise ValueError(
                "Case solution cannot be empty."
            )

        return True

    def generate_multiple_cases(self, count=5, difficulty=None):

        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError("Count must be an integer.")

        if count < 1 or count > 100:
            raise ValueError(
                "Count must be between 1 and 100."
            )

        cases = []

        for _ in range(count):
            cases.append(
                self.generate_case(difficulty)
            )

        return cases
