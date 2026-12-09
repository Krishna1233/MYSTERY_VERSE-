
# ============================================================
# MYSTERYVERSE - MYSTERY CASE MODEL
# ============================================================

from datetime import datetime
from uuid import uuid4


class MysteryCase:

    def __init__(
        self,
        case_type="Unknown Mystery",
        location="Unknown Location",
        incident="A mystery has occurred.",
        suspects=None,
        evidence=None,
        culprit=None,
        difficulty="Medium"
    ):

        self.case_id = str(uuid4())

        self.case_type = case_type
        self.title = case_type

        self.location = location
        self.incident = incident

        self.suspects = suspects or []
        self.evidence = evidence or []

        self.culprit = culprit
        self.difficulty = difficulty

        self.status = "Created"

        self.created_at = datetime.utcnow().isoformat()
        self.updated_at = self.created_at

        self.collected_evidence = []
        self.interviewed_suspects = []

        self.solution = None
        self.is_solved = False

    def to_dict(self):

        return {
            "case_id": self.case_id,
            "case_type": self.case_type,
            "title": self.title,
            "location": self.location,
            "incident": self.incident,
            "suspects": self.suspects,
            "evidence": self.evidence,
            "culprit": self.culprit,
            "difficulty": self.difficulty,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "collected_evidence": self.collected_evidence,
            "interviewed_suspects": self.interviewed_suspects,
            "solution": self.solution,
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
