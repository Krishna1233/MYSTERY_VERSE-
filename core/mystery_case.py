
# ============================================================
# MYSTERYVERSE - MYSTERY CASE MODEL
# Compatible with DynamicCaseGenerator
# ============================================================

from datetime import datetime
from uuid import uuid4


class MysteryCase:

    def __init__(
        self,
        case_id=None,
        title=None,
        description=None,
        location="Unknown Location",
        suspects=None,
        evidence=None,
        culprit=None,
        solution=None,
        difficulty="Medium",
        case_type=None,
        incident=None,
        **kwargs
    ):

        self.case_id = case_id or str(uuid4())

        self.title = title or case_type or "Unknown Mystery"
        self.case_type = case_type or self.title

        self.description = description or incident or ""
        self.incident = incident or self.description

        self.location = location

        self.suspects = suspects if suspects is not None else []
        self.evidence = evidence if evidence is not None else []

        self.culprit = culprit
        self.solution = solution

        self.difficulty = difficulty
        self.status = "Created"

        self.created_at = datetime.utcnow().isoformat()
        self.updated_at = self.created_at

        self.collected_evidence = []
        self.interviewed_suspects = []

        self.is_solved = False

        # Preserve any additional fields supplied by other engines.
        for key, value in kwargs.items():
            setattr(self, key, value)

    def to_dict(self):

        return {
            "case_id": self.case_id,
            "title": self.title,
            "case_type": self.case_type,
            "description": self.description,
            "incident": self.incident,
            "location": self.location,
            "suspects": self.suspects,
            "evidence": self.evidence,
            "culprit": self.culprit,
            "solution": self.solution,
            "difficulty": self.difficulty,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "collected_evidence": self.collected_evidence,
            "interviewed_suspects": self.interviewed_suspects,
            "is_solved": self.is_solved
        }

    def update_status(self, status):

        self.status = status
        self.updated_at = datetime.utcnow().isoformat()

    def collect_evidence(self, evidence):

        if evidence not in self.collected_evidence:
            self.collected_evidence.append(evidence)

        self.updated_at = datetime.utcnow().isoformat()

    def interview_suspect(self, suspect):

        if suspect not in self.interviewed_suspects:
            self.interviewed_suspects.append(suspect)

        self.updated_at = datetime.utcnow().isoformat()

    def solve(self, solution):

        self.solution = solution
        self.is_solved = True
        self.status = "Completed"
        self.updated_at = datetime.utcnow().isoformat()
