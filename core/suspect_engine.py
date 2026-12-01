
class SuspectEngine:

    def __init__(self):
        self._suspects = {}

    def validate_suspects(self, characters):

        if not isinstance(characters, (list, tuple)):
            return {
                "valid": False,
                "message": "Suspects must be a list or tuple."
            }

        if not characters:
            return {
                "valid": False,
                "message": "No suspects provided."
            }

        for index, character in enumerate(characters):

            if not isinstance(character, dict):
                return {
                    "valid": False,
                    "message": f"Invalid suspect at position {index + 1}."
                }

            if not str(character.get("name", "")).strip():
                return {
                    "valid": False,
                    "message": f"Suspect name missing at position {index + 1}."
                }

        return {
            "valid": True,
            "message": "Suspect validation successful."
        }

    def analyze_suspects(self, characters, culprit):

        validation = self.validate_suspects(characters)

        if not validation["valid"]:
            return []

        results = []

        for character in characters:

            name = str(character["name"]).strip()

            motive = character.get(
                "possible_motive", "Unknown"
            )

            is_culprit = name.casefold() == str(culprit).strip().casefold()

            results.append({
                "name": name,
                "possible_motive": motive,
                "investigation_priority": (
                    "High" if is_culprit else "Normal"
                ),
                "is_culprit": is_culprit
            })

        return results

    def register_suspect(self, case_id, suspect):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Valid case ID is required.")

        if not isinstance(suspect, dict):
            raise TypeError("Suspect must be a dictionary.")

        name = str(suspect.get("name", "")).strip()

        if not name:
            raise ValueError("Suspect name is required.")

        self._suspects.setdefault(case_id, [])

        existing_names = [
            item["name"].casefold()
            for item in self._suspects[case_id]
        ]

        if name.casefold() in existing_names:
            raise ValueError("Suspect already exists.")

        self._suspects[case_id].append(suspect.copy())

        return True

    def get_suspects(self, case_id):

        return [
            suspect.copy()
            for suspect in self._suspects.get(case_id, [])
        ]

    def get_suspect(self, case_id, name):

        for suspect in self._suspects.get(case_id, []):

            if suspect["name"].casefold() == name.casefold():
                return suspect.copy()

        return None

    def search_suspects(self, case_id, keyword):

        keyword = str(keyword).strip().casefold()

        if not keyword:
            return []

        return [
            suspect.copy()
            for suspect in self._suspects.get(case_id, [])
            if keyword in str(suspect).casefold()
        ]

    def remove_suspect(self, case_id, name):

        suspects = self._suspects.get(case_id, [])

        for index, suspect in enumerate(suspects):

            if suspect["name"].casefold() == name.casefold():
                del suspects[index]
                return True

        return False

    def get_suspect_count(self, case_id):

        return len(self._suspects.get(case_id, []))

    def clear_suspects(self, case_id):

        if case_id not in self._suspects:
            return False

        del self._suspects[case_id]
        return True
