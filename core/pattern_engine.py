
from collections import Counter
import re


class PatternEngine:

    def extract_patterns(self, items):
        if not items:
            return {
                "repeated_patterns": [],
                "total_items": 0
            }

        normalized_items = [
            str(item).strip().lower()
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

        for text in texts:
            words = re.findall(
                r"\b[a-zA-Z]{3,}\b",
                str(text).lower()
            )
            word_counts.update(words)

        return [
            {
                "word": word,
                "count": count
            }
            for word, count in word_counts.most_common(10)
        ]

    def compare_patterns(self, first_items, second_items):
        first = set(str(x).lower() for x in first_items)
        second = set(str(x).lower() for x in second_items)

        common = sorted(first.intersection(second))

        return {
            "common_patterns": common,
            "total_common": len(common)
        }
