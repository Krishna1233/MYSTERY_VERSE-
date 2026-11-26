
import re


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

        if re.search(r"[\x00-\x08\x0B\x0C\x0E-\x1F]", value):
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

        return bool(
            re.fullmatch(
                r"[a-fA-F0-9-]{36}",
                case_id
            )
        )

    def mask_sensitive_data(self, value):

        if not isinstance(value, str):
            return ""

        if len(value) <= 4:
            return "*" * len(value)

        return "*" * (len(value) - 4) + value[-4:]
