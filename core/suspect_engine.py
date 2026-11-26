
class SuspectEngine:

    def analyze_suspects(self, characters, culprit):

        results = []

        for character in characters:

            name = character["name"]
            motive = character.get(
                "possible_motive", "Unknown"
            )

            is_culprit = name == culprit

            results.append({
                "name": name,
                "possible_motive": motive,
                "investigation_priority": (
                    "High" if is_culprit else "Normal"
                ),
                "is_culprit": is_culprit
            })

        return results
