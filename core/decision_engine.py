
class DecisionEngine:

    def __init__(self):
        self.decisions = {}

    def record_decision(
        self, case_id, decision_id, choice
    ):

        if case_id not in self.decisions:
            self.decisions[case_id] = []

        decision = {
            "decision_id": decision_id,
            "choice": choice
        }

        self.decisions[case_id].append(decision)

        return True

    def get_decisions(self, case_id):

        return self.decisions.get(case_id, []).copy()

    def get_decision_count(self, case_id):

        return len(self.decisions.get(case_id, []))

    def clear_decisions(self, case_id):

        if case_id not in self.decisions:
            return False

        del self.decisions[case_id]
        return True
