
from copy import deepcopy
from datetime import datetime, timezone


class InvestigationEngine:

    VALID_STATUSES = {
        "In Progress",
        "Completed",
        "Cancelled"
    }

    def __init__(self):
        self.investigations = {}

    def _validate_case_id(self, case_id):
        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("A valid case ID is required.")

        return case_id.strip()

    def _get_timestamp(self):
        return datetime.now(timezone.utc).isoformat()

    def start_investigation(self, case_id):
        case_id = self._validate_case_id(case_id)

        if case_id in self.investigations:
            return False

        self.investigations[case_id] = {
            "collected_evidence": [],
            "interviewed_suspects": [],
            "status": "In Progress",
            "started_at": self._get_timestamp(),
            "completed_at": None
        }

        return True

    def _get_active_investigation(self, case_id):
        case_id = self._validate_case_id(case_id)

        investigation = self.investigations.get(case_id)

        if investigation is None:
            return None

        if investigation["status"] != "In Progress":
            return None

        return investigation

    def collect_evidence(self, case_id, evidence):
        investigation = self._get_active_investigation(case_id)

        if investigation is None:
            return False

        if evidence is None:
            return False

        if isinstance(evidence, str) and not evidence.strip():
            return False

        if evidence not in investigation["collected_evidence"]:
            investigation["collected_evidence"].append(
                deepcopy(evidence)
            )

        return True

    def interview_suspect(self, case_id, suspect):
        investigation = self._get_active_investigation(case_id)

        if investigation is None:
            return False

        if suspect is None:
            return False

        if isinstance(suspect, str) and not suspect.strip():
            return False

        if suspect not in investigation["interviewed_suspects"]:
            investigation["interviewed_suspects"].append(
                deepcopy(suspect)
            )

        return True

    def get_progress(self, case_id):
        case_id = self._validate_case_id(case_id)

        investigation = self.investigations.get(case_id)

        if investigation is None:
            return None

        result = deepcopy(investigation)

        result["evidence_count"] = len(
            result["collected_evidence"]
        )

        result["interview_count"] = len(
            result["interviewed_suspects"]
        )

        return result

    def close_investigation(self, case_id):
        investigation = self._get_active_investigation(case_id)

        if investigation is None:
            return False

        investigation["status"] = "Completed"
        investigation["completed_at"] = self._get_timestamp()

        return True

    def cancel_investigation(self, case_id):
        investigation = self._get_active_investigation(case_id)

        if investigation is None:
            return False

        investigation["status"] = "Cancelled"
        investigation["completed_at"] = self._get_timestamp()

        return True

    def investigation_exists(self, case_id):
        case_id = self._validate_case_id(case_id)
        return case_id in self.investigations

    def get_investigation_count(self):
        return len(self.investigations)

    def get_all_investigations(self):
        return deepcopy(self.investigations)

    def remove_investigation(self, case_id):
        case_id = self._validate_case_id(case_id)

        if case_id not in self.investigations:
            return False

        del self.investigations[case_id]
        return True

    def clear_investigations(self):
        self.investigations.clear()
        return True
