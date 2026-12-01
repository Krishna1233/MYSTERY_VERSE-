
from copy import deepcopy
from datetime import datetime, timezone


class ClueEngine:

    VALID_CATEGORIES = {
        "General",
        "Physical",
        "Digital",
        "Witness",
        "Document",
        "Forensic",
        "Environmental"
    }

    def __init__(self):
        self.case_clues = {}

    def add_clue(
        self, case_id, clue_id, description,
        category="General", hidden=False
    ):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Invalid case ID.")

        if not isinstance(clue_id, str) or not clue_id.strip():
            raise ValueError("Invalid clue ID.")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Clue description cannot be empty.")

        if not isinstance(category, str) or not category.strip():
            raise ValueError("Invalid clue category.")

        if not isinstance(hidden, bool):
            raise ValueError("Hidden must be a boolean.")

        case_id = case_id.strip()
        clue_id = clue_id.strip()

        if case_id not in self.case_clues:
            self.case_clues[case_id] = {}

        if clue_id in self.case_clues[case_id]:
            raise ValueError("Clue ID already exists.")

        self.case_clues[case_id][clue_id] = {
            "description": description.strip(),
            "category": category.strip(),
            "hidden": hidden,
            "discovered": not hidden,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "discovered_at": (
                datetime.now(timezone.utc).isoformat()
                if not hidden else None
            )
        }

        return True

    def discover_clue(self, case_id, clue_id):

        clues = self.case_clues.get(case_id, {})

        if clue_id not in clues:
            return False

        if not clues[clue_id]["discovered"]:
            clues[clue_id]["discovered"] = True
            clues[clue_id]["discovered_at"] = (
                datetime.now(timezone.utc).isoformat()
            )

        return True

    def get_discovered_clues(self, case_id):

        clues = self.case_clues.get(case_id, {})

        return {
            clue_id: deepcopy(clue)
            for clue_id, clue in clues.items()
            if clue["discovered"]
        }

    def get_all_clues(self, case_id):

        return deepcopy(
            self.case_clues.get(case_id, {})
        )

    def count_discovered_clues(self, case_id):

        return len(self.get_discovered_clues(case_id))

    def count_all_clues(self, case_id):

        return len(self.get_all_clues(case_id))

    def get_clue(self, case_id, clue_id):

        clue = self.case_clues.get(
            case_id, {}
        ).get(clue_id)

        return deepcopy(clue) if clue else None

    def search_clues(self, case_id, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.strip().casefold()
        results = []

        for clue_id, clue in self.get_all_clues(case_id).items():

            searchable = (
                clue["description"] + " " + clue["category"]
            ).casefold()

            if keyword in searchable:
                results.append({
                    "clue_id": clue_id,
                    **clue
                })

        return results

    def get_clues_by_category(self, case_id, category):

        if not isinstance(category, str):
            return {}

        return {
            clue_id: clue
            for clue_id, clue in self.get_all_clues(case_id).items()
            if clue["category"].casefold() == category.casefold()
        }

    def remove_clue(self, case_id, clue_id):

        clues = self.case_clues.get(case_id)

        if not clues or clue_id not in clues:
            return False

        del clues[clue_id]

        if not clues:
            del self.case_clues[case_id]

        return True

    def clear_case_clues(self, case_id):

        if case_id not in self.case_clues:
            return False

        del self.case_clues[case_id]
        return True

    def get_clue_statistics(self, case_id):

        clues = self.get_all_clues(case_id)

        discovered = sum(
            1 for clue in clues.values()
            if clue["discovered"]
        )

        return {
            "total": len(clues),
            "discovered": discovered,
            "undiscovered": len(clues) - discovered
        }
