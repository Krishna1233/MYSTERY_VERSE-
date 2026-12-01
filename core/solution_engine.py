
# ============================================================
# MYSTERYVERSE - SOLUTION ENGINE
# Advanced Investigation Verification System
# ============================================================

from copy import deepcopy


class SolutionEngine:

    def __init__(self):
        self._solutions = {}

    # ========================================================
    # 1. REGISTER SOLUTION
    # ========================================================

    def register_solution(
        self,
        case_id,
        solution,
        required_evidence,
        culprit=None
    ):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Valid case ID is required.")

        if case_id in self._solutions:
            raise ValueError("Solution already exists.")

        if not isinstance(solution, str) or not solution.strip():
            raise ValueError("A valid solution is required.")

        if not isinstance(required_evidence, (list, tuple, set)):
            raise TypeError(
                "Required evidence must be a list, tuple or set."
            )

        evidence = list(required_evidence)

        if not evidence:
            raise ValueError(
                "At least one evidence item is required."
            )

        if not all(
            isinstance(item, str) and item.strip()
            for item in evidence
        ):
            raise ValueError(
                "Evidence items must be non-empty strings."
            )

        if len(evidence) != len(set(evidence)):
            raise ValueError(
                "Duplicate evidence items are not allowed."
            )

        if culprit is not None:
            if not isinstance(culprit, str) or not culprit.strip():
                raise ValueError("Culprit must be a valid name.")

        self._solutions[case_id] = {
            "solution": solution,
            "required_evidence": deepcopy(evidence),
            "culprit": culprit
        }

        return True

    # ========================================================
    # 2. GET SOLUTION
    # ========================================================

    def get_solution(self, case_id):

        case_data = self._solutions.get(case_id)

        if case_data is None:
            return None

        return deepcopy(case_data)

    # ========================================================
    # 3. VERIFY INVESTIGATION
    # ========================================================

    def verify_investigation(
        self,
        case_id,
        collected_evidence,
        accused_suspect=None
    ):

        case_data = self._solutions.get(case_id)

        if case_data is None:
            return {
                "success": False,
                "message": "Solution not found."
            }

        if not isinstance(collected_evidence, (list, tuple, set)):
            return {
                "success": False,
                "message": (
                    "Collected evidence must be a list, tuple or set."
                )
            }

        if not all(
            isinstance(item, str) and item.strip()
            for item in collected_evidence
        ):
            return {
                "success": False,
                "message": "Invalid evidence items."
            }

        if accused_suspect is not None:
            if not isinstance(accused_suspect, str) or not accused_suspect.strip():
                return {
                    "success": False,
                    "message": "Invalid suspect name."
                }

        required = set(case_data["required_evidence"])
        collected = set(collected_evidence)

        missing = required - collected

        if missing:
            return {
                "success": False,
                "message": "Investigation is incomplete.",
                "missing_evidence": sorted(missing),
                "collected_count": len(collected),
                "required_count": len(required)
            }

        culprit = case_data["culprit"]

        if culprit is not None and accused_suspect is not None:
            if accused_suspect != culprit:
                return {
                    "success": False,
                    "message": "Incorrect suspect identified.",
                    "investigation_complete": True
                }

        result = {
            "success": True,
            "message": "Investigation completed.",
            "solution": case_data["solution"],
            "collected_count": len(collected),
            "required_count": len(required)
        }

        if culprit is not None:
            result["culprit"] = culprit

        return result

    # ========================================================
    # 4. CHECK SOLUTION EXISTENCE
    # ========================================================

    def solution_exists(self, case_id):

        return case_id in self._solutions

    # ========================================================
    # 5. GET SOLUTION COUNT
    # ========================================================

    def get_solution_count(self):

        return len(self._solutions)

    # ========================================================
    # 6. REMOVE SOLUTION
    # ========================================================

    def remove_solution(self, case_id):

        if case_id not in self._solutions:
            return False

        del self._solutions[case_id]

        return True

    # ========================================================
    # 7. CLEAR ALL SOLUTIONS
    # ========================================================

    def clear_solutions(self):

        self._solutions.clear()

        return True

    # ========================================================
    # 8. GET REQUIRED EVIDENCE
    # ========================================================

    def get_required_evidence(self, case_id):

        case_data = self._solutions.get(case_id)

        if case_data is None:
            return None

        return deepcopy(case_data["required_evidence"])

    # ========================================================
    # 9. CHECK EVIDENCE COMPLETION
    # ========================================================

    def check_evidence_completion(
        self,
        case_id,
        collected_evidence
    ):

        case_data = self._solutions.get(case_id)

        if case_data is None:
            return {
                "success": False,
                "message": "Solution not found."
            }

        if not isinstance(collected_evidence, (list, tuple, set)):
            return {
                "success": False,
                "message": "Invalid collected evidence."
            }

        required = set(case_data["required_evidence"])
        collected = set(collected_evidence)

        missing = required - collected

        return {
            "success": len(missing) == 0,
            "missing_evidence": sorted(missing),
            "collected_count": len(collected & required),
            "required_count": len(required)
        }


# ============================================================
# END OF SOLUTION ENGINE
# ============================================================
