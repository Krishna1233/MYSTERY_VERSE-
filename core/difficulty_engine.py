
class DifficultyEngine:

    LEVELS = {
        "Easy": {
            "clue_visibility": "High",
            "suspect_count": 2,
            "complexity": 1
        },
        "Medium": {
            "clue_visibility": "Normal",
            "suspect_count": 4,
            "complexity": 2
        },
        "Hard": {
            "clue_visibility": "Low",
            "suspect_count": 6,
            "complexity": 3
        }
    }

    def get_difficulty(self, level):
        return self.LEVELS.get(level, self.LEVELS["Medium"])

    def list_levels(self):
        return list(self.LEVELS.keys())

    def calculate_complexity(self, level):
        return self.get_difficulty(level)["complexity"]
