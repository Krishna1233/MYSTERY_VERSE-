
import re
from copy import deepcopy
from datetime import datetime, timezone


class EvidenceEngine:

    STOP_WORDS = {
        "the", "a", "an", "is", "are", "was",
        "were", "and", "or", "at", "in", "of",
        "to", "for", "with", "on", "by", "from"
    }

    def __init__(self):
        self._analysis_history = {}

    def _extract_keywords(self, text):

        words = re.findall(
            r"[a-zA-Z0-9]+",
            text.lower()
        )

        return {
            word for word in words
            if len(word) > 2
            and word not in self.STOP_WORDS
        }

    def analyze_evidence(self, evidence):

        if not isinstance(evidence, (list, tuple)):
            raise TypeError("Evidence must be a list or tuple.")

        findings = []
        seen = set()

        for index, item in enumerate(evidence, start=1):

            if isinstance(item, dict):
                description = item.get("description", "")
            elif isinstance(item, str):
                description = item
            else:
                continue

            if not isinstance(description, str):
                continue

            description = description.strip()

            if not description:
                continue

            normalized = description.casefold()

            if normalized in seen:
                continue

            seen.add(normalized)

            findings.append({
                "evidence_id": f"E{index:03}",
                "description": description,
                "keywords": sorted(
                    self._extract_keywords(description)
                )
            })

        connections = []

        for i in range(len(findings)):
            for j in range(i + 1, len(findings)):

                common = (
                    set(findings[i]["keywords"])
                    & set(findings[j]["keywords"])
                )

                if common:
                    connections.append({
                        "evidence_1": findings[i]["evidence_id"],
                        "evidence_2": findings[j]["evidence_id"],
                        "common_keywords": sorted(common)
                    })

        return {
            "evidence_count": len(findings),
            "findings": findings,
            "connections": connections
        }

    def analyze_case_evidence(self, case_id, evidence):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Valid case ID is required.")

        result = self.analyze_evidence(evidence)

        self._analysis_history[case_id.strip()] = {
            "analyzed_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "result": deepcopy(result)
        }

        return result

    def get_analysis_history(self, case_id):

        if not isinstance(case_id, str):
            return None

        history = self._analysis_history.get(case_id.strip())

        return deepcopy(history) if history else None

    def get_all_analysis_history(self):

        return deepcopy(self._analysis_history)

    def remove_analysis_history(self, case_id):

        if not isinstance(case_id, str):
            return False

        case_id = case_id.strip()

        if case_id not in self._analysis_history:
            return False

        del self._analysis_history[case_id]
        return True

    def clear_analysis_history(self):

        self._analysis_history.clear()
        return True
