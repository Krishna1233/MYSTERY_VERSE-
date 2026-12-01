
from copy import deepcopy


class DifficultyEngine:

    LEVELS = {
        "Easy": {
            "clue_visibility": "High",
            "suspect_count": 2,
            "complexity": 1,
            "hints_allowed": 5,
            "time_limit": 0
        },

        "Medium": {
            "clue_visibility": "Normal",
            "suspect_count": 4,
            "complexity": 2,
            "hints_allowed": 3,
            "time_limit": 30
        },

        "Hard": {
            "clue_visibility": "Low",
            "suspect_count": 6,
            "complexity": 3,
            "hints_allowed": 1,
            "time_limit": 20
        },

        "Expert": {
            "clue_visibility": "Minimal",
            "suspect_count": 8,
            "complexity": 4,
            "hints_allowed": 0,
            "time_limit": 15
        }
    }

    # --------------------------------------------------
    # GET DIFFICULTY
    # --------------------------------------------------

    def get_difficulty(self, level):

        return deepcopy(
            self.LEVELS.get(
                level,
                self.LEVELS["Medium"]
            )
        )

    # --------------------------------------------------
    # LIST LEVELS
    # --------------------------------------------------

    def list_levels(self):

        return list(self.LEVELS.keys())

    # --------------------------------------------------
    # CALCULATE COMPLEXITY
    # --------------------------------------------------

    def calculate_complexity(self, level):

        return self.get_difficulty(level)["complexity"]

    # --------------------------------------------------
    # VALIDATE LEVEL
    # --------------------------------------------------

    def is_valid_level(self, level):

        return level in self.LEVELS

    # --------------------------------------------------
    # GET LEVEL DETAILS
    # --------------------------------------------------

    def get_level_details(self, level):

        if not self.is_valid_level(level):
            return None

        return {
            "level": level,
            **self.get_difficulty(level)
        }

    # --------------------------------------------------
    # DYNAMIC DIFFICULTY ASSESSMENT
    # --------------------------------------------------

    def assess_case_difficulty(self, suspects, evidence):

        if not isinstance(suspects, (list, tuple)):
            raise ValueError("Suspects must be a list or tuple.")

        if not isinstance(evidence, (list, tuple)):
            raise ValueError("Evidence must be a list or tuple.")

        suspect_count = len(suspects)
        evidence_count = len(evidence)

        score = suspect_count + evidence_count

        if score <= 5:
            level = "Easy"

        elif score <= 9:
            level = "Medium"

        elif score <= 13:
            level = "Hard"

        else:
            level = "Expert"

        return {
            "level": level,
            "score": score,
            "suspect_count": suspect_count,
            "evidence_count": evidence_count,
            "configuration": self.get_difficulty(level)
        }

    # --------------------------------------------------
    # COMPARE DIFFICULTY LEVELS
    # --------------------------------------------------

    def compare_levels(self, level_one, level_two):

        if not self.is_valid_level(level_one):
            raise ValueError("Invalid first difficulty level.")

        if not self.is_valid_level(level_two):
            raise ValueError("Invalid second difficulty level.")

        first = self.calculate_complexity(level_one)
        second = self.calculate_complexity(level_two)

        if first > second:
            comparison = "First level is harder."

        elif first < second:
            comparison = "Second level is harder."

        else:
            comparison = "Both levels have equal complexity."

        return {
            "first_level": level_one,
            "second_level": level_two,
            "comparison": comparison
        }

    # --------------------------------------------------
    # GET HINT LIMIT
    # --------------------------------------------------

    def get_hint_limit(self, level):

        return self.get_difficulty(level)["hints_allowed"]

    # --------------------------------------------------
    # GET TIME LIMIT
    # --------------------------------------------------

    def get_time_limit(self, level):

        return self.get_difficulty(level)["time_limit"]

    # --------------------------------------------------
    # GET RECOMMENDED LEVEL
    # --------------------------------------------------

    def recommend_level(self, player_experience):

        if not isinstance(player_experience, int):
            raise ValueError(
                "Player experience must be an integer."
            )

        if player_experience < 0:
            raise ValueError(
                "Player experience cannot be negative."
            )

        if player_experience < 3:
            return "Easy"

        if player_experience < 10:
            return "Medium"

        if player_experience < 20:
            return "Hard"

        return "Expert"

    # --------------------------------------------------
    # GET DIFFICULTY SUMMARY
    # --------------------------------------------------

    def get_difficulty_summary(self):

        return {
            level: deepcopy(configuration)
            for level, configuration in self.LEVELS.items()
        }
