
class InvestigationEngine:

    def __init__(self):
        self.investigations = {}

    def start_investigation(self, case_id):

        if case_id in self.investigations:
            return False

        self.investigations[case_id] = {
            "collected_evidence": [],
            "interviewed_suspects": [],
            "status": "In Progress"
        }

        return True

    def collect_evidence(self, case_id, evidence):

        investigation = self.investigations.get(case_id)

        if not investigation:
            return False

        if evidence not in investigation["collected_evidence"]:
            investigation["collected_evidence"].append(evidence)

        return True

    def interview_suspect(self, case_id, suspect):

        investigation = self.investigations.get(case_id)

        if not investigation:
            return False

        if suspect not in investigation["interviewed_suspects"]:
            investigation["interviewed_suspects"].append(suspect)

        return True

    def get_progress(self, case_id):

        return self.investigations.get(case_id)

    def close_investigation(self, case_id):

        investigation = self.investigations.get(case_id)

        if not investigation:
            return False

        investigation["status"] = "Completed"
        return True
