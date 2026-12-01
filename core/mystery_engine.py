
# ============================================================
# MYSTERYVERSE - MYSTERY ENGINE
# Core Mystery Case Management System
# ============================================================

from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any


# ============================================================
# 1. MYSTERY CASE MODEL
# ============================================================

@dataclass
class MysteryCase:

    case_id: str
    title: str
    description: str
    location: str

    suspects: List[str] = field(default_factory=list)
    evidence: List[str] = field(default_factory=list)

    solution: Optional[str] = None


# ============================================================
# 2. MYSTERY ENGINE
# ============================================================

class MysteryEngine:

    def __init__(self):

        self._cases: Dict[str, MysteryCase] = {}


    # ========================================================
    # 3. REGISTER CASE
    # ========================================================

    def register_case(self, mystery_case: MysteryCase):

        if not isinstance(mystery_case, MysteryCase):
            raise TypeError(
                "Expected a MysteryCase object."
            )

        self.validate_case(mystery_case)

        if mystery_case.case_id in self._cases:
            raise ValueError(
                "Case ID already exists."
            )

        self._cases[mystery_case.case_id] = mystery_case

        return True


    # ========================================================
    # 4. VALIDATE CASE
    # ========================================================

    def validate_case(self, mystery_case: MysteryCase):

        if not mystery_case.case_id:
            raise ValueError("Case ID is required.")

        if not mystery_case.title:
            raise ValueError("Case title is required.")

        if not mystery_case.description:
            raise ValueError("Case description is required.")

        if not mystery_case.location:
            raise ValueError("Case location is required.")

        if not isinstance(mystery_case.suspects, list):
            raise TypeError("Suspects must be a list.")

        if not isinstance(mystery_case.evidence, list):
            raise TypeError("Evidence must be a list.")

        return True


    # ========================================================
    # 5. GET CASE
    # ========================================================

    def get_case(self, case_id: str):

        return self._cases.get(case_id)


    # ========================================================
    # 6. LIST ALL CASES
    # ========================================================

    def list_cases(self):

        return [
            {
                "case_id": case.case_id,
                "title": case.title,
                "description": case.description,
                "location": case.location,
                "suspects": list(case.suspects),
                "evidence": list(case.evidence),
                "solution": case.solution
            }
            for case in self._cases.values()
        ]


    # ========================================================
    # 7. REMOVE CASE
    # ========================================================

    def remove_case(self, case_id: str):

        if case_id not in self._cases:
            return False

        del self._cases[case_id]

        return True


    # ========================================================
    # 8. GET TOTAL CASE COUNT
    # ========================================================

    def get_case_count(self):

        return len(self._cases)


    # ========================================================
    # 9. CHECK CASE EXISTENCE
    # ========================================================

    def case_exists(self, case_id: str):

        return case_id in self._cases


    # ========================================================
    # 10. CLEAR ALL CASES
    # ========================================================

    def clear_cases(self):

        self._cases.clear()

        return True


    # ========================================================
    # 11. GET CASE SUMMARY
    # ========================================================

    def get_case_summary(self, case_id: str):

        case = self.get_case(case_id)

        if case is None:
            return None

        return {
            "case_id": case.case_id,
            "title": case.title,
            "location": case.location,
            "total_suspects": len(case.suspects),
            "total_evidence": len(case.evidence),
            "has_solution": case.solution is not None
        }


# ============================================================
# END OF MYSTERY ENGINE
# ============================================================
