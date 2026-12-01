
import re


class EvidenceEngine:

    STOP_WORDS = {
        "the", "a", "an", "is", "are", "was",
        "were", "and", "or", "at", "in", "of",
        "to", "for", "with", "on", "by", "from",
        "this", "that", "has", "have", "had"
    }

    def __init__(self):
        self._analysis_history = {}

    def _extract_keywords(self, text):

        if not isinstance(text, str):
            return set()

        words = re.findall(r"[a-zA-Z0-9]+", text.lower())

        return {
            word for word in words
            if len(word) > 2 and word not in self.STOP_WORDS
        }

    def _normalize_evidence(self, item):

        if isinstance(item, dict):
            description = str(
                item.get("description", "")
            ).strip()

            category = str(
                item.get("category", "General")
            ).strip