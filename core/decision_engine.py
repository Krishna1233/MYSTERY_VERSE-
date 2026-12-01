
from copy import deepcopy
from datetime import datetime, timezone


class DecisionEngine:

    def __init__(self):
        self.decisions = {}

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    def _validate_case_id(self, case_id):

        return (
            isinstance(case_id, str)
            and bool(case_id.strip())
        )

    def _validate_decision_id(self, decision_id):

        return (
            isinstance(decision_id, str)
            and bool(decision_id.strip())
        )

    # --------------------------------------------------
    # RECORD DECISION
    # --------------------------------------------------

    def record_decision(
        self, case_id, decision_id, choice
    ):

        if not self._validate_case_id(case_id):
            return False

        if not self._validate_decision_id(decision_id):
            return False

        if choice is None:
            return False

        if case_id not in self.decisions:
            self.decisions[case_id] = []

        decision = {
            "decision_id": decision_id,
            "choice": deepcopy(choice),
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.decisions[case_id].append(decision)

        return True

    # --------------------------------------------------
    # RECORD PLAYER CHOICE
    # --------------------------------------------------

    def record_player_choice(
        self,
        case_id,
        decision_id,
        choice,
        available_choices
    ):

        if not isinstance(available_choices, list):
            return {
                "success": False,
                "message": "Available choices must be a list."
            }

        if choice not in available_choices:
            return {
                "success": False,
                "message": "Invalid player choice."
            }

        success = self.record_decision(
            case_id,
            decision_id,
            choice
        )

        if not success:
            return {
                "success": False,
                "message": "Decision could not be recorded."
            }

        return {
            "success": True,
            "message": "Player choice recorded.",
            "decision_id": decision_id,
            "choice": deepcopy(choice)
        }

    # --------------------------------------------------
    # GET DECISIONS
    # --------------------------------------------------

    def get_decisions(self, case_id):

        return deepcopy(
            self.decisions.get(case_id, [])
        )

    # --------------------------------------------------
    # GET DECISION COUNT
    # --------------------------------------------------

    def get_decision_count(self, case_id):

        return len(
            self.decisions.get(case_id, [])
        )

    # --------------------------------------------------
    # GET LAST DECISION
    # --------------------------------------------------

    def get_last_decision(self, case_id):

        decisions = self.decisions.get(case_id, [])

        if not decisions:
            return None

        return deepcopy(decisions[-1])

    # --------------------------------------------------
    # SEARCH DECISIONS
    # --------------------------------------------------

    def find_decision(self, case_id, decision_id):

        decisions = self.decisions.get(case_id, [])

        for decision in decisions:

            if decision["decision_id"] == decision_id:
                return deepcopy(decision)

        return None

    # --------------------------------------------------
    # GET CHOICE HISTORY
    # --------------------------------------------------

    def get_choice_history(self, case_id):

        return [
            deepcopy(decision["choice"])
            for decision in self.decisions.get(case_id, [])
        ]

    # --------------------------------------------------
    # DECISION STATISTICS
    # --------------------------------------------------

    def get_decision_statistics(self, case_id):

        decisions = self.decisions.get(case_id, [])

        choice_counts = {}

        for decision in decisions:

            choice_key = str(decision["choice"])

            choice_counts[choice_key] = (
                choice_counts.get(choice_key, 0) + 1
            )

        return {
            "case_id": case_id,
            "total_decisions": len(decisions),
            "unique_decisions": len(
                set(
                    decision["decision_id"]
                    for decision in decisions
                )
            ),
            "choice_counts": choice_counts
        }

    # --------------------------------------------------
    # REMOVE LAST DECISION
    # --------------------------------------------------

    def undo_last_decision(self, case_id):

        decisions = self.decisions.get(case_id)

        if not decisions:
            return None

        return deepcopy(decisions.pop())

    # --------------------------------------------------
    # REMOVE SPECIFIC DECISION
    # --------------------------------------------------

    def remove_decision(self, case_id, decision_id):

        decisions = self.decisions.get(case_id)

        if not decisions:
            return False

        for index, decision in enumerate(decisions):

            if decision["decision_id"] == decision_id:

                del decisions[index]
                return True

        return False

    # --------------------------------------------------
    # CLEAR DECISIONS
    # --------------------------------------------------

    def clear_decisions(self, case_id):

        if case_id not in self.decisions:
            return False

        del self.decisions[case_id]

        return True

    # --------------------------------------------------
    # CLEAR ALL DECISIONS
    # --------------------------------------------------

    def clear_all_decisions(self):

        self.decisions.clear()

        return True

    # --------------------------------------------------
    # CHECK CASE HISTORY
    # --------------------------------------------------

    def has_decisions(self, case_id):

        return bool(
            self.decisions.get(case_id)
        )

    # --------------------------------------------------
    # TOTAL DECISIONS
    # --------------------------------------------------

    def get_total_decisions(self):

        return sum(
            len(decisions)
            for decisions in self.decisions.values()
        )
