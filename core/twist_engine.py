
import random
from copy import deepcopy

class TwistEngine:

    TWISTS = [
        "A trusted character is hiding an important secret.",
        "A key piece of evidence was deliberately misplaced.",
        "Two suspects have an undisclosed connection.",
        "The apparent motive was only a distraction.",
        "An unexpected witness reveals new information.",
        "The incident has a second hidden explanation."
    ]

    def __init__(self, seed=None):

        self._random = random.Random(seed)
        self._twist_history = {}

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    def _validate_case_id(self, case_id):

        return (
            isinstance(case_id, str)
            and bool(case_id.strip())
        )

    # --------------------------------------------------
    # GENERATE TWIST
    # --------------------------------------------------

    def generate_twist(self, used_twists=None):

        if used_twists is None:
            used_twists = []

        if not isinstance(used_twists, (list, tuple, set)):
            raise ValueError(
                "used_twists must be a list, tuple, or set."
            )

        available = [
            twist for twist in self.TWISTS
            if twist not in used_twists
        ]

        if not available:
            return None

        return self._random.choice(available)

    # --------------------------------------------------
    # GENERATE MULTIPLE TWISTS
    # --------------------------------------------------

    def generate_multiple_twists(
        self,
        count=3,
        used_twists=None
    ):

        if not isinstance(count, int) or isinstance(count, bool):
            raise ValueError("Count must be an integer.")

        if count < 1:
            raise ValueError("Count must be positive.")

        used = list(used_twists or [])

        if not isinstance(used_twists, (list, tuple, set, type(None))):
            raise ValueError(
                "used_twists must be a list, tuple, or set."
            )

        available = [
            twist for twist in self.TWISTS
            if twist not in used
        ]

        selected_count = min(count, len(available))

        return self._random.sample(
            available,
            selected_count
        )

    # --------------------------------------------------
    # GENERATE AND RECORD CASE TWIST
    # --------------------------------------------------

    def generate_case_twist(self, case_id):

        if not self._validate_case_id(case_id):
            raise ValueError("Invalid case ID.")

        history = self._twist_history.setdefault(
            case_id, []
        )

        twist = self.generate_twist(
            used_twists=[
                item["twist"] for item in history
            ]
        )

        if twist is None:
            return None

        record = {
            "twist_id": f"TW-{len(history) + 1:03d}",
            "twist": twist
        }

        history.append(record)

        return deepcopy(record)

    # --------------------------------------------------
    # GET TWIST HISTORY
    # --------------------------------------------------

    def get_twist_history(self, case_id):

        return deepcopy(
            self._twist_history.get(case_id, [])
        )

    # --------------------------------------------------
    # GET LAST TWIST
    # --------------------------------------------------

    def get_last_twist(self, case_id):

        history = self._twist_history.get(case_id, [])

        if not history:
            return None

        return deepcopy(history[-1])

    # --------------------------------------------------
    # GET TWIST COUNT
    # --------------------------------------------------

    def get_twist_count(self, case_id):

        return len(
            self._twist_history.get(case_id, [])
        )

    # --------------------------------------------------
    # CHECK REMAINING TWISTS
    # --------------------------------------------------

    def get_remaining_twist_count(self, case_id):

        used = {
            item["twist"]
            for item in self._twist_history.get(case_id, [])
        }

        return len([
            twist for twist in self.TWISTS
            if twist not in used
        ])

    # --------------------------------------------------
    # SEARCH TWIST
    # --------------------------------------------------

    def find_twist(self, case_id, twist_id):

        for item in self._twist_history.get(case_id, []):

            if item["twist_id"] == twist_id:
                return deepcopy(item)

        return None

    # --------------------------------------------------
    # REMOVE TWIST
    # --------------------------------------------------

    def remove_twist(self, case_id, twist_id):

        history = self._twist_history.get(case_id)

        if not history:
            return False

        for index, item in enumerate(history):

            if item["twist_id"] == twist_id:

                del history[index]
                return True

        return False

    # --------------------------------------------------
    # CLEAR CASE TWISTS
    # --------------------------------------------------

    def clear_twists(self, case_id):

        if case_id not in self._twist_history:
            return False

        del self._twist_history[case_id]

        return True

    # --------------------------------------------------
    # CLEAR ALL HISTORY
    # --------------------------------------------------

    def clear_all_twists(self):

        self._twist_history.clear()

        return True

    # --------------------------------------------------
    # GET AVAILABLE TWISTS
    # --------------------------------------------------

    def get_available_twists(self, case_id):

        used = {
            item["twist"]
            for item in self._twist_history.get(case_id, [])
        }

        return [
            twist for twist in self.TWISTS
            if twist not in used
        ]