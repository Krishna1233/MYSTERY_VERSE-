
class AlibiEngine:

    def __init__(self):
        self.alibis = {}

    def add_alibi(
        self, case_id, suspect,
        time_period, location, explanation
    ):
        if not all([
            case_id, suspect, time_period,
            location, explanation
        ]):
            raise ValueError("All fields are required.")

        if case_id not in self.alibis:
            self.alibis[case_id] = {}

        if suspect not in self.alibis[case_id]:
            self.alibis[case_id][suspect] = []

        self.alibis[case_id][suspect].append({
            "time_period": time_period,
            "location": location,
            "explanation": explanation,
            "verified": False
        })

        return True

    def get_alibi(self, case_id, suspect):
        records = self.alibis.get(case_id, {})
        return [
            item.copy()
            for item in records.get(suspect, [])
        ]

    def verify_alibi(self, case_id, suspect, index):
        records = self.alibis.get(case_id, {})
        suspect_records = records.get(suspect, [])

        if not isinstance(index, int):
            return False

        if index < 0 or index >= len(suspect_records):
            return False

        suspect_records[index]["verified"] = True
        return True

    def get_all_alibis(self, case_id):
        records = self.alibis.get(case_id, {})
        return {
            suspect: [item.copy() for item in entries]
            for suspect, entries in records.items()
        }
