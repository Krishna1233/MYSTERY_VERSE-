
import re
import uuid


class SecurityEngine:

    MAX_INPUT_LENGTH = 2000

    def validate_input(self, value):

        if not isinstance(value, str):
            return {
                "valid": False,
                "message": "Invalid input type."
            }

        value = value.strip()

        if not value:
            return {
                "valid": False,
                "message": "Input cannot be empty."
            }

        if len(value) > self.MAX_INPUT_LENGTH:
            return {
                "valid": False,
                "message": "Input is too long."
            }

        if re.search(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]", value):
            return {
                "valid": False,
                "message": "Input contains invalid characters."
            }

        return {
            "valid": True,
            "message": "Input accepted.",
            "cleaned_input": value
        }

    def validate_case_id(self, case_id):

        if not isinstance(case_id, str):
            return False

        try:
            parsed_id = uuid.UUID(case_id)
            return str(parsed_id) == case_id.lower()
        except (ValueError, AttributeError, TypeError):
            return False

    def mask_sensitive_data(self, value):

        if not isinstance(value, str):
            return ""

        if len(value) <= 4:
            return "*" * len(value)

        return "*" * (len(value) - 4) + value[-4:]

    def validate_text_list(self, values):

        if not isinstance(values, list):
            return {
                "valid": False,
                "message": "Expected a list."
            }

        results = []

        for item in values:
            result = self.validate_input(item)

            if not result["valid"]:
                return {
                    "valid": False,
                    "message": "One or more list items are invalid."
                }

            results.append(result["cleaned_input"])

        return {
            "valid": True,
            "message": "All items accepted.",
            "cleaned_items": results
        }

    def redact_sensitive_data(self, text):

        if not isinstance(text, str):
            return ""

        text = re.sub(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            "[REDACTED EMAIL]",
            text
        )

        text = re.sub(
            r"\b(?:\+?\d[\d\s().-]{7,}\d)\b",
            "[REDACTED PHONE]",
            text
        )

        return text
