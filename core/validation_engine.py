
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

        if not isinstance(blueprint, dict):
            return {
                "valid": False,
                "errors": ["Blueprint must be a dictionary."]
            }

        for field in self.REQUIRED_FIELDS:
            if field not in blueprint:
                errors.append(f"Missing field: {field}")

        if errors:
            return {
                "valid": False,
                "errors": errors
            }

        # Validate text fields
        for field in [
            "case_type",
            "location",
            "incident",
            "culprit",
            "solution"
        ]:
            value = blueprint[field]

            if not isinstance(value, str) or not value.strip():
                errors.append(
                    f"{field} must be a non-empty string."
                )

        # Validate suspects
        suspects = blueprint["suspects"]

        if not isinstance(suspects, list):
            errors.append("Suspects must be a list.")
            suspects = []
        else:
            if not suspects:
                errors.append("No suspects provided.")

            if any(
                not isinstance(s, str) or not s.strip()
                for s in suspects
            ):
                errors.append(
                    "Every suspect must be a non-empty string."
                )

        # Validate culprit
        culprit = blueprint["culprit"]

        if isinstance(culprit, str) and suspects:
            if culprit not in suspects:
                errors.append(
                    "Culprit must be included in suspects."
                )

        # Validate evidence
        evidence = blueprint["evidence"]

        if not isinstance(evidence, list):
            errors.append("Evidence must be a list.")
        elif not evidence:
            errors.append("No evidence provided.")
        elif any(
            not isinstance(item, str) or not item.strip()
            for item in evidence
        ):
            errors.append(
                "Every evidence item must be a non-empty string."
            )

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }

    def validate_blueprints(self, blueprints):

        if not isinstance(blueprints, list):
            return {
                "valid": False,
                "total": 0,
                "valid_count": 0,
                "invalid_count": 0,
                "results": [],
                "errors": ["Blueprints must be a list."]
            }

        results = []

        for index, blueprint in enumerate(blueprints):
            result = self.validate_blueprint(blueprint)

            results.append({
                "index": index,
                "result": result
            })

        valid_count = sum(
            1 for item in results
            if item["result"]["valid"]
        )

        return {
            "valid": valid_count == len(blueprints),
            "total": len(blueprints),
            "valid_count": valid_count,
            "invalid_count": len(blueprints) - valid_count,
            "results": results
        }
