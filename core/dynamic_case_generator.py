
# ============================================================
# MYSTERYVERSE - DYNAMIC CASE GENERATOR
# Advanced Mystery Case Generation System
# ============================================================

import random
import uuid
from copy import deepcopy

from core.mystery_engine import MysteryCase
from core.mystery_data import MYSTERY_BLUEPRINTS


class DynamicCaseGenerator:

    def __init__(self, seed=None):

        self.random = random.Random(seed)

        if not isinstance(MYSTERY_BLUEPRINTS, list):
            raise TypeError(
                "MYSTERY_BLUEPRINTS must be a list."
            )

        if not MYSTERY_BLUEPRINTS:
            raise ValueError(
                "No mystery blueprints available."
            )

        self.blueprints = MYSTERY_BLUEPRINTS

    # ========================================================
    # 1. GENERATE SINGLE MYSTERY CASE
    # ========================================================

    def generate_case(self):

        blueprint = self.random.choice(
            self.blueprints
        )

        self.validate_blueprint(blueprint)

        case = MysteryCase(
            case_id=str(uuid.uuid4()),

            title=blueprint["case_type"],

            description=blueprint["incident"],

            location=blueprint["location"],

            suspects=deepcopy(
                blueprint["suspects"]
            ),

            evidence=deepcopy(
                blueprint["evidence"]
            ),

            solution=blueprint["solution"]
        )

        self.validate_case(case)

        return case

    # ========================================================
    # 2. VALIDATE BLUEPRINT
    # ========================================================

    def validate_blueprint(self, blueprint):

        if not isinstance(blueprint, dict):
            raise TypeError(
                "Blueprint must be a dictionary."
            )

        required_fields = [
            "case_type",
            "incident",
            "location",
            "suspects",
            "evidence",
            "solution"
        ]

        for field in required_fields:

            if field not in blueprint:
                raise ValueError(
                    f"Missing blueprint field: {field}"
                )

        for field in [
            "case_type",
            "incident",
            "location",
            "solution"
        ]:

            value = blueprint[field]

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Invalid blueprint value: {field}"
                )

        if not isinstance(blueprint["suspects"], list):
            raise TypeError(
                "Suspects must be a list."
            )

        if not isinstance(blueprint["evidence"], list):
            raise TypeError(
                "Evidence must be a list."
            )

        if len(blueprint["suspects"]) < 2:
            raise ValueError(
                "At least two suspects are required."
            )

        if len(blueprint["evidence"]) < 2:
            raise ValueError(
                "At least two evidence items are required."
            )

        if not all(
            isinstance(item, str) and item.strip()
            for item in blueprint["suspects"]
        ):
            raise ValueError(
                "Every suspect must be a non-empty string."
            )

        if not all(
            isinstance(item, str) and item.strip()
            for item in blueprint["evidence"]
        ):
            raise ValueError(
                "Every evidence item must be a non-empty string."
            )

        return True

    # ========================================================
    # 3. VALIDATE GENERATED CASE
    # ========================================================

    def validate_case(self, case):

        if not isinstance(case, MysteryCase):
            raise TypeError(
                "Generated object must be a MysteryCase."
            )

        if not case.case_id:
            raise ValueError("Case ID is missing.")

        if not case.title:
            raise ValueError("Case title is missing.")

        if not case.description:
            raise ValueError("Case description is missing.")

        if not case.location:
            raise ValueError("Case location is missing.")

        if not case.suspects:
            raise ValueError("Case suspects are missing.")

        if not case.evidence:
            raise ValueError("Case evidence is missing.")

        if not case.solution:
            raise ValueError("Case solution is missing.")

        return True

    # ========================================================
    # 4. GENERATE MULTIPLE CASES
    # ========================================================

    def generate_multiple_cases(self, count=5):

        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError(
                "Count must be an integer."
            )

        if count < 1 or count > 100:
            raise ValueError(
                "Count must be between 1 and 100."
            )

        return [
            self.generate_case()
            for _ in range(count)
        ]

    # ========================================================
    # 5. GET BLUEPRINT COUNT
    # ========================================================

    def get_blueprint_count(self):

        return len(self.blueprints)

    # ========================================================
    # 6. GET AVAILABLE MYSTERY TYPES
    # ========================================================

    def get_mystery_types(self):

        return [
            blueprint["case_type"]
            for blueprint in self.blueprints
            if isinstance(blueprint, dict)
            and isinstance(blueprint.get("case_type"), str)
        ]


# ============================================================
# END OF DYNAMIC CASE GENERATOR
# ============================================================
