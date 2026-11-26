
class ValidationEngine:

    REQUIRED_FIELDS = [
        "case_type",
        "location",
        "incident",
        "suspects",
        "culprit",
        "evidence",
        "solution"
    ]

    def validate_blueprint(self, blueprint):

        errors = []

        for field in self.REQUIRED_FIELDS:
            if field not in blueprint:
                errors.append(
                    f"Missing field: {field}"
                )

        if errors:
            return {
                "valid": False,
                "errors": errors
            }

        suspects = blueprint["suspects"]
        culprit = blueprint["culprit"]
        evidence = blueprint["evidence"]

        if not suspects:
            errors.append("No suspects provided.")

        if culprit not in suspects:
            errors.append(
                "Culprit must be included in suspects."
            )

        if not evidence:
            errors.append("No evidence provided.")

        if not blueprint["solution"]:
            errors.append("Solution is missing.")

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }
