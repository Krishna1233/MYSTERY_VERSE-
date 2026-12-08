
# ============================================================
# MYSTERYVERSE - DYNAMIC CASE GENERATOR
# 10 LEVEL SELECTABLE CASE GENERATION
# ============================================================

from copy import deepcopy
import random
import uuid

from core.mystery_data import (
    MYSTERY_BLUEPRINTS,
    get_all_blueprints,
    get_blueprint_by_type,
    validate_blueprints
)


class DynamicCaseGenerator:

    def __init__(self):
        validate_blueprints()
        self.blueprints = get_all_blueprints()

    # --------------------------------------------------------
    # GET ALL AVAILABLE LEVELS
    # --------------------------------------------------------

    def get_mystery_types(self):
        return [
            item["case_type"]
            for item in self.blueprints
        ]

    def get_blueprint_count(self):
        return len(self.blueprints)

    def get_all_levels(self):
        return deepcopy(self.blueprints)

    # --------------------------------------------------------
    # GENERATE CASE FROM BLUEPRINT
    # --------------------------------------------------------

    def _build_case(self, blueprint):

        from core.mystery_case import MysteryCase

        case_id = str(uuid.uuid4())

        case = MysteryCase(
            case_id=case_id,
            title=blueprint["case_type"],
            description=blueprint["incident"],
            location=blueprint["location"],
            suspects=deepcopy(blueprint["suspects"]),
            evidence=deepcopy(blueprint["evidence"]),
            culprit=blueprint["culprit"],
            solution=blueprint["solution"],
            difficulty="Medium"
        )

        return case

    # --------------------------------------------------------
    # GENERATE RANDOM CASE (OLD FEATURE PRESERVED)
    # --------------------------------------------------------

    def generate_case(self):

        blueprint = deepcopy(random.choice(self.blueprints))

        return self._build_case(blueprint)

    # --------------------------------------------------------
    # GENERATE SELECTED LEVEL
    # --------------------------------------------------------

    def generate_case_by_type(self, case_type):

        if not isinstance(case_type, str):
            raise ValueError("Invalid mystery level.")

        blueprint = get_blueprint_by_type(case_type)

        if blueprint is None:
            raise ValueError(
                f"Mystery level not found: {case_type}"
            )

        return self._build_case(blueprint)

    # --------------------------------------------------------
    # GENERATE MULTIPLE CASES
    # --------------------------------------------------------

    def generate_multiple_cases(self, count=3):

        if not isinstance(count, int) or count < 1:
            raise ValueError("Count must be a positive integer.")

        return [
            self.generate_case()
            for _ in range(count)
        ]


# ============================================================
# END OF DYNAMIC CASE GENERATOR
# ============================================================
