
class RiskEngine:

    RISK_LEVELS = {
        "Low": 1,
        "Medium": 2,
        "High": 3,
        "Critical": 4
    }

    def __init__(self):
        self.case_risks = {}

    def add_risk(
        self, case_id, description,
        level="Medium", category="General"
    ):
        if not all([case_id, description]):
            raise ValueError("Required fields are missing.")

        if level not in self.RISK_LEVELS:
            raise ValueError("Invalid risk level.")

        if case_id not in self.case_risks:
            self.case_risks[case_id] = []

        risk = {
            "description": description,
            "level": level,
            "category": category,
            "priority": self.RISK_LEVELS[level]
        }

        self.case_risks[case_id].append(risk)
        return risk.copy()

    def get_risks(self, case_id):
        return [
            risk.copy()
            for risk in self.case_risks.get(case_id, [])
        ]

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
