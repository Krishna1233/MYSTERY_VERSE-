
import random


class CharacterEngine:

    PERSONALITIES = [
        "Secretive",
        "Honest",
        "Manipulative",
        "Nervous",
        "Intelligent",
        "Ambitious"
    ]

    MOTIVES = [
        "Personal revenge",
        "Financial benefit",
        "Hidden secrets",
        "Jealousy",
        "Personal protection",
        "Unknown reasons"
    ]

    def generate_characters(self, suspects):

        characters = []

        for name in suspects:

            characters.append({
                "name": name,
                "personality": random.choice(
                    self.PERSONALITIES
                ),
                "possible_motive": random.choice(
                    self.MOTIVES
                ),
                "background": (
                    f"{name} has a connection "
                    "to the mystery."
                )
            })

        return characters
