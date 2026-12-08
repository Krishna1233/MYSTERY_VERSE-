
# ============================================================
# MYSTERYVERSE - LEVEL MANAGER
# 10 Selectable Mystery Levels
# ============================================================

from copy import deepcopy

from core.mystery_data import (
    MYSTERY_BLUEPRINTS,
    get_blueprint_by_type,
    validate_blueprints
)


class MysteryLevelManager:

    def __init__(self):

        validate_blueprints()

        self.levels = deepcopy(MYSTERY_BLUEPRINTS)

        self.selected_level = None

    # --------------------------------------------------------
    # ALL LEVELS
    # --------------------------------------------------------

    def get_all_levels(self):

        result = []

        for index, blueprint in enumerate(self.levels, start=1):

            result.append({
                "level_id": index,
                "case_type": blueprint["case_type"],
                "location": blueprint["location"],
                "incident": blueprint["incident"],
                "suspect_count": len(blueprint["suspects"]),
                "evidence_count": len(blueprint["evidence"])
            })

        return result

    # --------------------------------------------------------
    # LEVEL COUNT
    # --------------------------------------------------------

    def get_level_count(self):

        return len(self.levels)

    # --------------------------------------------------------
    # SELECT LEVEL
    # --------------------------------------------------------

    def select_level(self, case_type):

        if not isinstance(case_type, str):
            raise ValueError("Invalid level name.")

        case_type = case_type.strip()

        blueprint = get_blueprint_by_type(case_type)

        if blueprint is None:
            raise ValueError(
                f"Level not found: {case_type}"
            )

        self.selected_level = case_type

        return self.get_selected_level()

    # --------------------------------------------------------
    # SELECT LEVEL BY NUMBER
    # --------------------------------------------------------

    def select_level_by_number(self, level_number):

        if not isinstance(level_number, int):
            raise ValueError("Level number must be an integer.")

        if level_number < 1 or level_number > len(self.levels):
            raise ValueError("Invalid level number.")

        blueprint = self.levels[level_number - 1]

        return self.select_level(blueprint["case_type"])

    # --------------------------------------------------------
    # GET SELECTED LEVEL
    # --------------------------------------------------------

    def get_selected_level(self):

        if self.selected_level is None:
            return None

        blueprint = get_blueprint_by_type(
            self.selected_level
        )

        return deepcopy(blueprint)

    # --------------------------------------------------------
    # GAME READY DATA
    # --------------------------------------------------------

    def get_game_data(self, case_type=None):

        if case_type is not None:
            blueprint = get_blueprint_by_type(case_type)

        else:
            blueprint = self.get_selected_level()

        if blueprint is None:
            raise ValueError("Select a valid mystery level first.")

        return {
            "case_type": blueprint["case_type"],
            "title": blueprint["case_type"],
            "location": blueprint["location"],
            "incident": blueprint["incident"],
            "suspects": [
                {
                    "id": f"suspect_{index + 1}",
                    "name": suspect,
                    "interviewed": False
                }
                for index, suspect in enumerate(
                    blueprint["suspects"]
                )
            ],
            "evidence": [
                {
                    "id": f"evidence_{index + 1}",
                    "name": evidence,
                    "description": evidence,
                    "collected": False
                }
                for index, evidence in enumerate(
                    blueprint["evidence"]
                )
            ],
            "evidence_count": len(blueprint["evidence"]),
            "suspect_count": len(blueprint["suspects"])
        }

    # --------------------------------------------------------
    # RESET SELECTION
    # --------------------------------------------------------

    def reset_selection(self):

        self.selected_level = None

        return True

    # --------------------------------------------------------
    # CHECK LEVEL
    # --------------------------------------------------------

    def level_exists(self, case_type):

        if not isinstance(case_type, str):
            return False

        return any(
            item["case_type"] == case_type.strip()
            for item in self.levels
        )


# ============================================================
# END OF LEVEL MANAGER
# ============================================================
