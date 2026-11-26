
class SolutionEngine:

    def __init__(self):
        self._solutions = {}

    def register_solution(self, case_id, solution, required_evidence):

        if case_id in self._solutions:
            raise ValueError("Solution already exists.")

        self._solutions[case_id] = {
            "solution": solution,
            "required_evidence": required_evidence
        }

        return True

    def get_solution(self, case_id):

        return self._solutions.get(case_id)

    def verify_investigation(self, case_id, collected_evidence):

        case_data = self._solutions.get(case_id)

        if not case_data:
            return {
                "success": False,
                "message": "Solution not found."
            }

        required = set(case_data["required_evidence"])
        collected = set(collected_evidence)

        missing = required - collected

        if missing:
            return {
                "success": False,
                "message": "Investigation is incomplete.",
                "missing_evidence": sorted(missing)
            }

        return {
            "success": True,
            "message": "Investigation completed.",
            "solution": case_data["solution"]
        }
