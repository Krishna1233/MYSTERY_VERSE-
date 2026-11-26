
class ClueEngine:

    def __init__(self):
        self.case_clues = {}

    def add_clue(
        self, case_id, clue_id, description,
        category="General", hidden=False
    ):

        if case_id not in self.case_clues:
            self.case_clues[case_id] = {}

        if clue_id in self.case_clues[case_id]:
            raise ValueError("Clue ID already exists.")

        self.case_clues[case_id][clue_id] = {
            "description": description,
            "category": category,
            "hidden": hidden,
            "discovered": not hidden
        }

        return True

    def discover_clue(self, case_id, clue_id):

        clues = self.case_clues.get(case_id, {})

        if clue_id not in clues:
            return False

        clues[clue_id]["discovered"] = True
        return True

    def get_discovered_clues(self, case_id):

        clues = self.case_clues.get(case_id, {})

        return {
            clue_id: clue.copy()
            for clue_id, clue in clues.items()
            if clue["discovered"]
        }

    def get_all_clues(self, case_id):

        return {
            clue_id: clue.copy()
            for clue_id, clue in self.case_clues.get(
                case_id, {}
            ).items()
        }

    def count_discovered_clues(self, case_id):

        return len(self.get_discovered_clues(case_id))
