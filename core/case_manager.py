
class CaseManager:

    def __init__(self):
        self.cases = {}

    def create_case(self, case_id, case_data):
        if not case_id or not isinstance(case_data, dict):
            raise ValueError("Valid case information is required.")

        if case_id in self.cases:
            raise ValueError("Case already exists.")

        self.cases[case_id] = case_data.copy()
        return True

    def get_case(self, case_id):
        case = self.cases.get(case_id)
        return case.copy() if case else None

    def list_cases(self):
        return [
            {
                "case_id": case_id,
                "title": data.get("title", "Untitled Case"),
                "location": data.get("location", "Unknown")
            }
            for case_id, data in self.cases.items()
        ]

    def update_case(self, case_id, updates):
        if case_id not in self.cases:
            return False

        if not isinstance(updates, dict):
            raise ValueError("Updates must be a dictionary.")

        self.cases[case_id].update(updates)
        return True

    def delete_case(self, case_id):
        if case_id not in self.cases:
            return False

        del self.cases[case_id]
        return True

    def count_cases(self):
        return len(self.cases)
