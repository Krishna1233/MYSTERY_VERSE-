
# ============================================================
# MYSTERYVERSE - MYSTERY ENGINE
# Core Mystery Case Management System
# ============================================================

from dataclasses import dataclass, field
from typing import Optional, List, Dict
from copy import deepcopy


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
    culprit: Optional[str] = None
    difficulty: str = "Medium"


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

        self._cases[mystery_case.case_id] = deepcopy(
            mystery_case
        )

        return True

    # ========================================================
    # 4. VALIDATE CASE
    # ========================================================

    def validate_case(self, mystery_case: MysteryCase):

        for field_name in [
            "case_id",
            "title",
            "description",
            "location"
        ]:
            value = getattr(mystery_case, field_name)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{field_name} must be a non-empty string."
                )

        if not isinstance(mystery_case.suspects, list):
            raise TypeError("Suspects must be a list.")

        if not isinstance(mystery_case.evidence, list):
            raise TypeError("Evidence must be a list.")

        if not mystery_case.suspects:
            raise ValueError("At least one suspect is required.")

        if not mystery_case.evidence:
            raise ValueError("At least one evidence item is required.")

        if any(
            not isinstance(item, str) or not item.strip()
            for item in mystery_case.suspects
        ):
            raise ValueError(
                "Every suspect must be a non-empty string."
            )

        if any(
            not isinstance(item, str) or not item.strip()
            for item in mystery_case.evidence
        ):
            raise ValueError(
                "Every evidence item must be a non-empty string."
            )

        if mystery_case.solution is not None:
            if not isinstance(mystery_case.solution, str):
                raise TypeError("Solution must be a string.")

        if mystery_case.culprit is not None:
            if mystery_case.culprit not in mystery_case.suspects:
                raise ValueError(
                    "Culprit must be included in suspects."
                )

        if not isinstance(mystery_case.difficulty, str):
            raise TypeError("Difficulty must be a string.")

        return True

    # ========================================================
    # 5. GET CASE
    # ========================================================

    def get_case(self, case_id: str):

        case = self._cases.get(case_id)

        return deepcopy(case) if case is not None else None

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
                "suspects": deepcopy(case.suspects),
                "evidence": deepcopy(case.evidence),
                "solution": case.solution,
                "culprit": case.culprit,
                "difficulty": case.difficulty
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
            "has_solution": case.solution is not None,
            "has_culprit": case.culprit is not None,
            "difficulty": case.difficulty
        }


# ============================================================
# END OF MYSTERY ENGINE
# ============================================================
