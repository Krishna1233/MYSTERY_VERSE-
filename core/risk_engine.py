
from copy import deepcopy
from datetime import datetime, timezone


class RiskEngine:

    RISK_LEVELS = {
        "Low": 1,
        "Medium": 2,
        "High": 3,
        "Critical": 4
    }

    def __init__(self):
        self.case_risks = {}
        self._next_risk_id = {}

    def add_risk(
        self, case_id, description,
        level="Medium", category="General"
    ):

        for name, value in {
            "case_id": case_id,
            "description": description,
            "level": level,
            "category": category
        }.items():

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{name} must be a non-empty string."
                )

        case_id = case_id.strip()
        description = description.strip()
        level = level.strip().title()
        category = category.strip()

        if level not in self.RISK_LEVELS:
            raise ValueError("Invalid risk level.")

        if case_id not in self.case_risks:
            self.case_risks[case_id] = []
            self._next_risk_id[case_id] = 1

        risk = {
            "risk_id": self._next_risk_id[case_id],
            "description": description,
            "level": level,
            "category": category,
            "priority": self.RISK_LEVELS[level],
            "status": "Open",
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        self._next_risk_id[case_id] += 1
        self.case_risks[case_id].append(risk)

        return deepcopy(risk)

    def get_risks(self, case_id):

        return deepcopy(
            self.case_risks.get(case_id, [])
        )

    def get_priority_risks(self, case_id):

        return sorted(
            self.get_risks(case_id),
            key=lambda risk: risk["priority"],
            reverse=True
        )

    def get_risk_summary(self, case_id):

        risks = self.get_risks(case_id)

        summary = {
            level: 0 for level in self.RISK_LEVELS
        }

        for risk in risks:
            summary[risk["level"]] += 1

        return {
            "total_risks": len(risks),
            "by_level": summary
        }

    def get_risk_score(self, case_id):

        risks = self.get_risks(case_id)

        total_score = sum(
            risk["priority"] for risk in risks
            if risk["status"] == "Open"
        )

        return {
            "score": total_score,
            "risk_count": len(risks),
            "assessment": self._get_assessment(total_score)
        }

    def _get_assessment(self, score):

        if score >= 10:
            return "Critical"

        if score >= 6:
            return "High"

        if score >= 3:
            return "Medium"

        return "Low"

    def get_risk(self, case_id, risk_id):

        for risk in self.case_risks.get(case_id, []):

            if risk["risk_id"] == risk_id:
                return deepcopy(risk)

        return None

    def update_risk_status(
        self, case_id, risk_id, status
    ):

        allowed_statuses = {
            "Open", "Mitigated", "Closed"
        }

        if status not in allowed_statuses:
            raise ValueError("Invalid risk status.")

        for risk in self.case_risks.get(case_id, []):

            if risk["risk_id"] == risk_id:
                risk["status"] = status
                risk["updated_at"] = (
                    datetime.now(timezone.utc).isoformat()
                )
                return True

        return False

    def search_risks(self, case_id, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.strip().casefold()

        return [
            risk for risk in self.get_risks(case_id)
            if keyword in (
                risk["description"] + " "
                + risk["category"]
            ).casefold()
        ]

    def remove_risk(self, case_id, risk_id):

        risks = self.case_risks.get(case_id)

        if risks is None:
            return False

        for index, risk in enumerate(risks):

            if risk["risk_id"] == risk_id:
                del risks[index]

                if not risks:
                    del self.case_risks[case_id]
                    self._next_risk_id.pop(case_id, None)

                return True

        return False

    def clear_risks(self, case_id):

        if case_id not in self.case_risks:
            return False

        del self.case_risks[case_id]
        self._next_risk_id.pop(case_id, None)

        return True
