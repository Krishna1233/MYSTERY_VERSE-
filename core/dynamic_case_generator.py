# ============================================================
# MYSTERYVERSE - DYNAMIC CASE GENERATOR
# Advanced Mystery Case Generation System
# ============================================================

import random
import uuid
from copy import deepcopy

from core.mystery_engine import MysteryCase
from core.mystery_data import MYSTERY_BLUEPRINTS
from core.validation_engine import ValidationEngine


class DynamicCaseGenerator:

    def __init__(self, seed=None):

        self.random = random.Random(seed)

        self.validation_engine = ValidationEngine()

        if not isinstance(MYSTERY_BLUEPRINTS, list):
            raise TypeError(
                "MYSTERY_BLUEPRINTS must be a list."
            )

        if not MYSTERY_BLUEPRINTS:
            raise ValueError(
                "No mystery blueprints available."
            )

        self.blueprints = deepcopy(MYSTERY_BLUEPRINTS)

        self.validate_all_blueprints()

    # ========================================================
    # 1. VALIDATE ALL BLUEPRINTS
    # ========================================================

    def validate_all_blueprints(self):

        result = self.validation_engine.validate_blueprints(
            self.blueprints
        )

        if not result["valid"]:

            errors = []

            for item in result["results"]:

                if not item["result"]["valid"]:

                    errors.append({
                        "blueprint_index": item["index"],
                        "errors": item["result"]["errors"]
                    })

            raise ValueError(
                f"Invalid mystery blueprints: {errors}"
            )

        return result

    # ========================================================
    # 2. GENERATE SINGLE MYSTERY CASE
    # ========================================================

    def generate_case(self):

        blueprint = self.random.choice(self.blueprints)

        self.validate_blueprint(blueprint)

        case = MysteryCase(
            case_id=str(uuid.uuid4()),
            title=blueprint["case_type"],
            description=blueprint["incident"],
            location=blueprint["location"],
            suspects=deepcopy(blueprint["suspects"]),
            evidence=deepcopy(blueprint["evidence"]),
            solution=blueprint["solution"],
            culprit=blueprint["culprit"],
            difficulty=blueprint.get("difficulty", "Medium")
        )

        self.validate_case(case)

        return case

    # ========================================================
    # 3. VALIDATE BLUEPRINT
    # ========================================================

    def validate_blueprint(self, blueprint):

        result = self.validation_engine.validate_blueprint(
            blueprint
        )

        if not result["valid"]:

            raise ValueError(
                f"Invalid blueprint: {result['errors']}"
            )

        return True

    # ========================================================
    # 4. VALIDATE GENERATED CASE
    # ========================================================

    def validate_case(self, case):

        if not isinstance(case, MysteryCase):

            raise TypeError(
                "Generated object must be a MysteryCase."
            )

        required_values = {
            "case_id": case.case_id,
            "title": case.title,
            "description": case.description,
            "location": case.location,
            "solution": case.solution
        }

        for field, value in required_values.items():

            if not isinstance(value, str) or not value.strip():

                raise ValueError(
                    f"Invalid generated case field: {field}"
                )

        if not isinstance(case.suspects, list) or len(case.suspects) < 2:

            raise ValueError(
                "At least two suspects are required."
            )

        if not isinstance(case.evidence, list) or len(case.evidence) < 2:

            raise ValueError(
                "At least two evidence items are required."
            )

        if case.culprit not in case.suspects:

            raise ValueError(
                "Generated case culprit must be a valid suspect."
            )

        return True

    # ========================================================
    # 5. GENERATE MULTIPLE CASES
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
    # 6. GET BLUEPRINT COUNT
    # ========================================================

    def get_blueprint_count(self):

        return len(self.blueprints)

    # ========================================================
    # 7. GET AVAILABLE MYSTERY TYPES
    # ========================================================

    def get_mystery_types(self):

        return [
            blueprint["case_type"]
            for blueprint in self.blueprints
        ]


# ============================================================
# END OF DYNAMIC CASE GENERATOR
# ============================================================