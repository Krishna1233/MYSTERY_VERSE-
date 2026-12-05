
import random
from copy import deepcopy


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

    def __init__(self, seed=None):
        self.random = random.Random(seed)

    def validate_suspects(self, suspects):

        if not isinstance(suspects, (list, tuple)):
            return {
                "valid": False,
                "message": "Suspects must be a list or tuple."
            }

        if not suspects:
            return {
                "valid": False,
                "message": "At least one suspect is required."
            }

        seen = set()

        for index, name in enumerate(suspects):

            if not isinstance(name, str) or not name.strip():
                return {
                    "valid": False,
                    "message": f"Invalid suspect at position {index + 1}."
                }

            normalized = name.strip().casefold()

            if normalized in seen:
                return {
                    "valid": False,
                    "message": f"Duplicate suspect: {name.strip()}"
                }

            seen.add(normalized)

        return {
            "valid": True,
            "message": "Suspects validated successfully."
        }

    def generate_characters(self, suspects):

        validation = self.validate_suspects(suspects)

        if not validation["valid"]:
            raise ValueError(validation["message"])

        characters = []

        for name in suspects:

            name = name.strip()

            character = {
                "name": name,
                "personality": self.random.choice(
                    self.PERSONALITIES
                ),
                "possible_motive": self.random.choice(
                    self.MOTIVES
                ),
                "background": (
                    f"{name} has a connection "
                    "to the mystery."
                )
            }

            characters.append(character)

        return characters

    def generate_character(self, name):

        validation = self.validate_suspects([name])

        if not validation["valid"]:
            raise ValueError(validation["message"])

        return self.generate_characters([name])[0]

    def validate_character(self, character):

        if not isinstance(character, dict):
            return {
                "valid": False,
                "message": "Character must be a dictionary."
            }

        required_fields = [
            "name",
            "personality",
            "possible_motive",
            "background"
        ]

        for field in required_fields:

            value = character.get(field)

            if not isinstance(value, str) or not value.strip():
                return {
                    "valid": False,
                    "message": f"Invalid or missing field: {field}"
                }

        return {
            "valid": True,
            "message": "Character validated successfully."
        }

    def get_character_profile(self, character):

        validation = self.validate_character(character)

        if not validation["valid"]:
            raise ValueError(validation["message"])

        return deepcopy({
            "name": character["name"],
            "personality": character["personality"],
            "possible_motive": character["possible_motive"],
            "background": character["background"]
        })

    def get_personalities(self):
        return self.PERSONALITIES.copy()

    def get_motives(self):
        return self.MOTIVES.copy()
