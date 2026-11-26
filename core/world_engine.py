
import random


class WorldEngine:

    ENVIRONMENTS = {
        "Abandoned Mansion": {
            "atmosphere": "Dark and mysterious",
            "weather": "Stormy",
            "visibility": "Low"
        },
        "Old Railway Station": {
            "atmosphere": "Silent and deserted",
            "weather": "Foggy",
            "visibility": "Limited"
        },
        "Hidden Laboratory": {
            "atmosphere": "Scientific and secretive",
            "weather": "Unknown",
            "visibility": "Normal"
        },
        "Forgotten Museum": {
            "atmosphere": "Ancient and eerie",
            "weather": "Rainy",
            "visibility": "Low"
        },
        "Mountain Guest House": {
            "atmosphere": "Isolated and suspenseful",
            "weather": "Snowy",
            "visibility": "Limited"
        }
    }

    def generate_world(self, location):

        environment = self.ENVIRONMENTS.get(location)

        if environment is None:
            environment = {
                "atmosphere": "Mysterious",
                "weather": random.choice([
                    "Rainy", "Foggy", "Stormy", "Clear"
                ]),
                "visibility": "Normal"
            }

        return {
            "location": location,
            "environment": environment.copy()
        }

    def list_locations(self):

        return list(self.ENVIRONMENTS.keys())
