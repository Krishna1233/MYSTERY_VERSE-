
from datetime import datetime, timezone


class ReportEngine:

    def generate_report(
        self,
        case_id,
        case_details,
        investigation_data=None,
        evidence_data=None,
        witness_data=None
    ):
        if not case_id or not isinstance(case_details, dict):
            raise ValueError("Valid case details are required.")

        report = {
            "report_id": f"REPORT-{case_id}",
            "case_id": case_id,
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "case_details": case_details.copy(),
            "investigation": investigation_data or {},
            "evidence": evidence_data or {},
            "witnesses": witness_data or {},
            "summary": self.create_summary(
                case_details,
                evidence_data,
                witness_data
            )
        }

        return report

    def create_summary(
        self,
        case_details,
        evidence_data=None,
        witness_data=None
    ):
        return {
            "case_title": case_details.get(
                "title", "Unknown Case"
            ),
            "evidence_count": (
                evidence_data or {}
            ).get("evidence_count", 0),
            "witness_count": len(witness_data or {}),
            "status": "Report Generated"
        }

    def export_text(self, report):
        lines = [
            "MYSTERYVERSE INVESTIGATION REPORT",
            "=" * 40,
            f"Case ID: {report['case_id']}",
            f"Generated: {report['generated_at']}",
            f"Title: {report['summary']['case_title']}",
            f"Evidence Count: {report['summary']['evidence_count']}",
            f"Witness Count: {report['summary']['witness_count']}",
            "",
            "CASE DETAILS",
            str(report["case_details"]),
            "",
            "INVESTIGATION DATA",
            str(report["investigation"]),
            "",
            "EVIDENCE DATA",
            str(report["evidence"]),
            "",
            "WITNESS DATA",
            str(report["witnesses"])
        ]

        return "\n".join(lines)
