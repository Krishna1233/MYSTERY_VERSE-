
import re


class EvidenceEngine:

    STOP_WORDS = {
        "the", "a", "an", "is", "are", "was",
        "were", "and", "or", "at", "in", "of",
        "to", "for", "with", "on"
    }

    def _extract_keywords(self, text):
        words = re.findall(r"[a-zA-Z0-9]+", text.lower())

        return {
            word for word in words
            if len(word) > 2 and word not in self.STOP_WORDS
        }

    def analyze_evidence(self, evidence):

        if not evidence:
            return {
                "evidence_count": 0,
                "findings": [],
                "connections": []
            }

        findings = []

        for index, item in enumerate(evidence, start=1):

            if isinstance(item, dict):
                description = str(
                    item.get("description", "")
                ).strip()
            else:
                description = str(item).strip()

            if not description:
                continue

            findings.append({
                "evidence_id": f"E{index:03}",
                "description": description,
                "keywords": self._extract_keywords(description)
            })

        connections = []

        for i in range(len(findings)):
            for j in range(i + 1, len(findings)):

                common = (
                    findings[i]["keywords"]
                    & findings[j]["keywords"]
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

