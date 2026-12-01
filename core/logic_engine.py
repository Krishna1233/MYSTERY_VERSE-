
import re
from difflib import SequenceMatcher
from collections import Counter


class LogicEngine:

    # --------------------------------------------------
    # TEXT NORMALIZATION
    # --------------------------------------------------

    def _normalize_text(self, text):

        if not isinstance(text, str):
            return ""

        return " ".join(
            re.findall(r"[a-zA-Z0-9]+", text.lower())
        )

    # --------------------------------------------------
    # EVIDENCE AND SUSPECT CONNECTIONS
    # --------------------------------------------------

    def analyze_connections(self, evidence, suspects):

        if not isinstance(evidence, (list, tuple)):
            raise ValueError("Evidence must be a list or tuple.")

        if not isinstance(suspects, (list, tuple)):
            raise ValueError("Suspects must be a list or tuple.")

        connections = []

        for clue in evidence:

            clue_text = self._normalize_text(str(clue))

            for suspect in suspects:

                suspect_name = str(suspect).strip()

                if not suspect_name:
                    continue

                normalized_name = self._normalize_text(
                    suspect_name
                )

                if not normalized_name:
                    continue

                pattern = (
                    r"(?<![a-zA-Z0-9])"
                    + re.escape(normalized_name)
                    + r"(?![a-zA-Z0-9])"
                )

                if re.search(pattern, clue_text):

                    connections.append({
                        "suspect": suspect,
                        "evidence": clue,
                        "connection": "Name mentioned in evidence"
                    })

        return {
            "total_connections": len(connections),
            "connections": connections
        }

    # --------------------------------------------------
    # COMPARE TWO STATEMENTS
    # --------------------------------------------------

    def compare_statements(
        self,
        statement_one,
        statement_two
    ):

        if not isinstance(statement_one, str):
            raise ValueError("First statement must be a string.")

        if not isinstance(statement_two, str):
            raise ValueError("Second statement must be a string.")

        first = self._normalize_text(statement_one)
        second = self._normalize_text(statement_two)

        if first == second:

            return {
                "consistent": True,
                "similarity": 1.0,
                "message": "Statements match."
            }

        similarity = SequenceMatcher(
            None,
            first,
            second
        ).ratio()

        return {
            "consistent": False,
            "similarity": round(similarity, 3),
            "message": "Statements differ and need investigation."
        }

    # --------------------------------------------------
    # FIND COMMON KEYWORDS
    # --------------------------------------------------

    def find_common_keywords(self, text_one, text_two):

        first_words = set(
            self._normalize_text(text_one).split()
        )

        second_words = set(
            self._normalize_text(text_two).split()
        )

        return sorted(first_words & second_words)

    # --------------------------------------------------
    # KEYWORD FREQUENCY
    # --------------------------------------------------

    def analyze_keyword_frequency(self, evidence):

        if not isinstance(evidence, (list, tuple)):
            raise ValueError("Evidence must be a list or tuple.")

        words = []

        for item in evidence:

            if isinstance(item, dict):
                text = str(item.get("description", ""))
            else:
                text = str(item)

            words.extend(
                self._normalize_text(text).split()
            )

        frequency = Counter(words)

        return {
            "total_words": len(words),
            "unique_words": len(frequency),
            "frequency": dict(
                frequency.most_common()
            )
        }

    # --------------------------------------------------
    # FIND CONTRADICTIONS
    # --------------------------------------------------

    def find_statement_differences(
        self,
        statement_one,
        statement_two
    ):

        if not isinstance(statement_one, str):
            raise ValueError("First statement must be a string.")

        if not isinstance(statement_two, str):
            raise ValueError("Second statement must be a string.")

        first_words = set(
            self._normalize_text(statement_one).split()
        )

        second_words = set(
            self._normalize_text(statement_two).split()
        )

        return {
            "common_words": sorted(
                first_words & second_words
            ),
            "only_in_first": sorted(
                first_words - second_words
            ),
            "only_in_second": sorted(
                second_words - first_words
            )
        }

    # --------------------------------------------------
    # EVIDENCE MATCHING
    # --------------------------------------------------

    def match_evidence_to_suspect(
        self,
        evidence,
        suspect_name
    ):

        if not isinstance(suspect_name, str):
            raise ValueError("Suspect name must be a string.")

        if not isinstance(evidence, (list, tuple)):
            raise ValueError("Evidence must be a list or tuple.")

        result = []

        target = self._normalize_text(suspect_name)

        if not target:
            return result

        for item in evidence:

            if isinstance(item, dict):
                description = str(
                    item.get("description", "")
                )
            else:
                description = str(item)

            normalized = self._normalize_text(description)

            pattern = (
                r"(?<![a-zA-Z0-9])"
                + re.escape(target)
                + r"(?![a-zA-Z0-9])"
            )

            if re.search(pattern, normalized):
                result.append(item)

        return result

    # --------------------------------------------------
    # LOGIC ANALYSIS SUMMARY
    # --------------------------------------------------

    def generate_logic_report(self, evidence, suspects):

        connection_report = self.analyze_connections(
            evidence,
            suspects
        )

        keyword_report = self.analyze_keyword_frequency(
            evidence
        )

        return {
            "total_evidence": len(evidence),
            "total_suspects": len(suspects),
            "total_connections": connection_report[
                "total_connections"
            ],
            "connections": connection_report["connections"],
            "keyword_analysis": keyword_report
        }
