
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class MysteryCase:
    case_id: str
    title: str
    description: str
    location: str
    suspects: list = field(default_factory=list)
    evidence: list = field(default_factory=list)
    solution: Optional[str] = None


class MysteryEngine:

    def __init__(self):
        self._cases = {}

    def register_case(self, mystery_case: MysteryCase):
        if mystery_case.case_id in self._cases:
            raise ValueError("Case ID already exists.")

        self._cases[mystery_case.case_id] = mystery_case
        return True

    def get_case(self, case_id: str):
        return self._cases.get(case_id)

    def list_cases(self):
        return [
            {
                "case_id": case.case_id,
                "title": case.title,
                "location": case.location
            }
            for case in self._cases.values()
        ]

    def remove_case(self, case_id: str):
        if case_id not in self._cases:
            return False

        del self._cases[case_id]
        return True
