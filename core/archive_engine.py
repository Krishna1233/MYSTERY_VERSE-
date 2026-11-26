
from datetime import datetime, timezone
import copy


class ArchiveEngine:

    def __init__(self):
        self.archived_cases = {}

    def archive_case(self, case_id, case_data):
        if not case_id or not isinstance(case_data, dict):
            raise ValueError("Valid case data is required.")

        if case_id in self.archived_cases:
            raise ValueError("Case is already archived.")

        self.archived_cases[case_id] = {
            "case_data": copy.deepcopy(case_data),
            "archived_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        return True

    def get_archived_case(self, case_id):
        record = self.archived_cases.get(case_id)

        if record is None:
            return None

        return copy.deepcopy(record)

    def list_archived_cases(self):
        return [
            {
                "case_id": case_id,
                "archived_at": record["archived_at"],
                "title": record["case_data"].get(
                    "title", "Untitled Case"
                )
            }
            for case_id, record in self.archived_cases.items()
        ]

    def restore_case(self, case_id):
        record = self.archived_cases.pop(case_id, None)

        if record is None:
            return None

        return copy.deepcopy(record["case_data"])

    def delete_archive(self, case_id):
        if case_id not in self.archived_cases:
            return False

        del self.archived_cases[case_id]
        return True

    def count_archived_cases(self):
        return len(self.archived_cases)
