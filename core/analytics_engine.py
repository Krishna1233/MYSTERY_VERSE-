
class AnalyticsEngine:

    def generate_case_analytics(
        self,
        cases,
        evidence_count=0,
        witness_count=0,
        completed_investigations=0
    ):
        if not isinstance(cases, list):
            raise ValueError("Cases must be a list.")

        total_cases = len(cases)

        locations = [
            case.get("location", "Unknown")
            for case in cases
            if isinstance(case, dict)
        ]

        location_stats = {}

        for location in locations:
            location_stats[location] = (
                location_stats.get(location, 0) + 1
            )

        return {
            "total_cases": total_cases,
            "total_evidence": evidence_count,
            "total_witnesses": witness_count,
            "completed_investigations": completed_investigations,
            "active_investigations": max(
                0, total_cases - completed_investigations
            ),
            "location_statistics": location_stats
        }

    def calculate_completion_rate(
        self, total_cases, completed_cases
    ):
        if total_cases <= 0:
            return 0

        if completed_cases < 0 or completed_cases > total_cases:
            raise ValueError("Invalid completed case count.")

        return round(
            (completed_cases / total_cases) * 100, 2
        )

    def get_case_summary(self, cases):
        return [
            {
                "title": case.get("title", "Untitled"),
                "location": case.get("location", "Unknown"),
                "suspect_count": len(case.get("suspects", [])),
                "evidence_count": len(case.get("evidence", []))
            }
            for case in cases
            if isinstance(case, dict)
        ]
