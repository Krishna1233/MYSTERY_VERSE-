
from copy import deepcopy
from datetime import datetime, timezone
import json


class ReportEngine:

    def generate_report(
        self,
        case_id,
        case_details,
        investigation_data=None,
        evidence_data=None,
        witness_data=None
    ):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Valid case ID is required.")

        if not isinstance(case_details, dict):
            raise ValueError("Valid case details are required.")

        for name, value in {
            "investigation_data": investigation_data,
            "evidence_data": evidence_data,
            "witness_data": witness_data
        }.items():

            if value is not None and not isinstance(value, dict):
                raise ValueError(f"{name} must be a dictionary.")

        case_details = deepcopy(case_details)
        investigation_data = deepcopy(investigation_data or {})
        evidence_data = deepcopy(evidence_data or {})
        witness_data = deepcopy(witness_data or {})

        generated_at = datetime.now(timezone.utc).isoformat()

        report = {
            "report_id": f"REPORT-{case_id.strip()}",
            "case_id": case_id.strip(),
            "generated_at": generated_at,
            "case_details": case_details,
            "investigation": investigation_data,
            "evidence": evidence_data,
            "witnesses": witness_data,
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

        evidence_data = evidence_data or {}
        witness_data = witness_data or {}

        evidence_count = evidence_data.get("evidence_count")

        if not isinstance(evidence_count, int):
            findings = evidence_data.get("findings", [])
            evidence_count = (
                len(findings) if isinstance(findings, list) else 0
            )

        return {
            "case_title": case_details.get(
                "title", "Unknown Case"
            ),
            "evidence_count": evidence_count,
            "witness_count": len(witness_data),
            "status": "Report Generated"
        }

    def export_text(self, report):

        if not isinstance(report, dict):
            raise ValueError("Report must be a dictionary.")

        summary = report.get("summary", {})

        if not isinstance(summary, dict):
            summary = {}

        lines = [
            "MYSTERYVERSE INVESTIGATION REPORT",
            "=" * 45,
            f"Report ID: {report.get('report_id', 'N/A')}",
            f"Case ID: {report.get('case_id', 'N/A')}",
            f"Generated: {report.get('generated_at', 'N/A')}",
            f"Title: {summary.get('case_title', 'Unknown Case')}",
            f"Evidence Count: {summary.get('evidence_count', 0)}",
            f"Witness Count: {summary.get('witness_count', 0)}",
            "",
            "CASE DETAILS",
            json.dumps(
                report.get("case_details", {}),
                indent=4,
                ensure_ascii=False,
                default=str
            ),
            "",
            "INVESTIGATION DATA",
            json.dumps(
                report.get("investigation", {}),
                indent=4,
                ensure_ascii=False,
                default=str
            ),
            "",
            "EVIDENCE DATA",
            json.dumps(
                report.get("evidence", {}),
                indent=4,
                ensure_ascii=False,
                default=str
            ),
            "",
            "WITNESS DATA",
            json.dumps(
                report.get("witnesses", {}),
                indent=4,
                ensure_ascii=False,
                default=str
            )
        ]

        return "\n".join(lines)

    def export_json(self, report):

        if not isinstance(report, dict):
            raise ValueError("Report must be a dictionary.")

        return json.dumps(
            report,
            indent=4,
            ensure_ascii=False,
            default=str
        )

    def get_report_filename(self, report):

        case_id = str(report.get("case_id", "unknown"))

        safe_id = "".join(
            char for char in case_id
            if char.isalnum() or char in "-_"
        )

        return f"mysteryverse_report_{safe_id or 'unknown'}.json"
