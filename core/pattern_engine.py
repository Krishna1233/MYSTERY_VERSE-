
from collections import Counter
import re


class PatternEngine:

    STOP_WORDS = {
        "the", "and", "for", "are", "was", "were",
        "with", "this", "that", "from", "have",
        "has", "had", "been", "into", "their"
    }

    def extract_patterns(self, items):

        if not items:
            return {
                "repeated_patterns": [],
                "total_items": 0
            }

        normalized_items = [
            str(item).strip().casefold()
            for item in items
            if str(item).strip()
        ]

        counts = Counter(normalized_items)

        repeated = [
            {
                "pattern": pattern,
                "occurrences": count
            }
            for pattern, count in counts.items()
            if count > 1
        ]

        return {
            "repeated_patterns": repeated,
            "total_items": len(normalized_items)
        }

    def extract_common_words(self, texts):

        word_counts = Counter()

        for text in texts or []:

            words = re.findall(
                r"\b[a-zA-Z]{3,}\b",
                str(text).casefold()
            )

            word_counts.update(
                word for word in words
                if word not in self.STOP_WORDS
            )

        return [
            {
                "word": word,
                "count": count
            }
            for word, count in word_counts.most_common(10)
        ]

    def compare_patterns(self, first_items, second_items):

        first = {
            str(item).strip().casefold()
            for item in (first_items or [])
            if str(item).strip()
        }

        second = {
            str(item).strip().casefold()
            for item in (second_items or [])
            if str(item).strip()
        }

        common = sorted(first.intersection(second))

        return {
            "common_patterns": common,
            "total_common": len(common),
            "first_only": sorted(first - second),
            "second_only": sorted(second - first)
        }

    def find_keyword_patterns(self, texts, minimum_count=2):

        if not isinstance(minimum_count, int) or minimum_count < 1:
            raise ValueError("minimum_count must be a positive integer.")

        word_counts = Counter()

        for text in texts or []:

            words = set(
                re.findall(r"\b[a-zA-Z]{3,}\b", str(text).casefold())
            )

            word_counts.update(
                word for word in words
                if word not in self.STOP_WORDS
            )

        return [
            {
                "keyword": word,
                "occurrences": count
            }
            for word, count in word_counts.most_common()
            if count >= minimum_count
        ]

    def analyze_similarity(self, first_text, second_text):

        first_words = set(
            re.findall(r"\b[a-zA-Z]{3,}\b", str(first_text).casefold())
        ) - self.STOP_WORDS

        second_words = set(
            re.findall(r"\b[a-zA-Z]{3,}\b", str(second_text).casefold())
        ) - self.STOP_WORDS

        common = sorted(first_words & second_words)
        total = len(first_words | second_words)

        similarity = (
            round(len(common) / total * 100, 2)
            if total else 0.0
        )

        return {
            "similarity_percentage": similarity,
            "common_keywords": common,
            "is_related": similarity >= 20
        }

    def get_pattern_summary(self, items):

        result = self.extract_patterns(items)

        return {
            "total_items": result["total_items"],
            "repeated_count": len(result["repeated_patterns"]),
            "repeated_patterns": result["repeated_patterns"]
        }
