
import random
from copy import deepcopy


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

    def __init__(self, seed=None):

        self._random = random.Random(seed)
        self._world_history = {}
        self._custom_locations = {}

    # --------------------------------------------------
    # GENERATE WORLD
    # --------------------------------------------------

    def generate_world(self, location):

        if not isinstance(location, str) or not location.strip():
            raise ValueError("A valid location is required.")

        location = location.strip()

        environment = self.ENVIRONMENTS.get(location)

        if environment is None:
            environment = self._custom_locations.get(location)

        if environment is None:
            environment = {
                "atmosphere": "Mysterious",
                "weather": self._random.choice([
                    "Rainy",
                    "Foggy",
                    "Stormy",
                    "Clear"
                ]),
                "visibility": "Normal"
            }

        return {
            "location": location,
            "environment": deepcopy(environment)
        }

    # --------------------------------------------------
    # LIST LOCATIONS
    # --------------------------------------------------

    def list_locations(self):

        return list(
            dict.fromkeys(
                list(self.ENVIRONMENTS.keys())
                + list(self._custom_locations.keys())
            )
        )

    # --------------------------------------------------
    # GET LOCATION PROFILE
    # --------------------------------------------------

    def get_location_profile(self, location):

        if not isinstance(location, str):
            return None

        environment = self.ENVIRONMENTS.get(location)

        if environment is None:
            environment = self._custom_locations.get(location)

        if environment is None:
            return None

        return {
            "location": location,
            "environment": deepcopy(environment)
        }

    # --------------------------------------------------
    # ADD CUSTOM LOCATION
    # --------------------------------------------------

    def add_location(
        self,
        location,
        atmosphere,
        weather,
        visibility
    ):

        if not isinstance(location, str) or not location.strip():
            return False

        if location in self.ENVIRONMENTS:
            return False

        if location in self._custom_locations:
            return False

        values = [atmosphere, weather, visibility]

        if not all(
            isinstance(value, str) and value.strip()
            for value in values
        ):
            return False

        self._custom_locations[location.strip()] = {
            "atmosphere": atmosphere.strip(),
            "weather": weather.strip(),
            "visibility": visibility.strip()
        }

        return True

    # --------------------------------------------------
    # REMOVE CUSTOM LOCATION
    # --------------------------------------------------

    def remove_location(self, location):

        if location not in self._custom_locations:
            return False

        del self._custom_locations[location]

        return True

    # --------------------------------------------------
    # RANDOM LOCATION
    # --------------------------------------------------

    def generate_random_world(self):

        locations = self.list_locations()

        if not locations:
            return None

        location = self._random.choice(locations)

        return self.generate_world(location)

    # --------------------------------------------------
    # GENERATE MULTIPLE WORLDS
    # --------------------------------------------------

    def generate_multiple_worlds(self, count=3):

        if not isinstance(count, int) or isinstance(count, bool):
            raise ValueError("Count must be an integer.")

        if count < 1:
            raise ValueError("Count must be positive.")

        worlds = []

        for _ in range(count):
            worlds.append(self.generate_random_world())

        return worlds

    # --------------------------------------------------
    # SAVE WORLD TO CASE HISTORY
    # --------------------------------------------------

    def register_world(self, case_id, location):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Valid case ID is required.")

        world = self.generate_world(location)

        self._world_history[case_id] = deepcopy(world)

        return deepcopy(world)

    # --------------------------------------------------
    # GET CASE WORLD
    # --------------------------------------------------

    def get_case_world(self, case_id):

        world = self._world_history.get(case_id)

        if world is None:
            return None

        return deepcopy(world)

    # --------------------------------------------------
    # SEARCH LOCATIONS
    # --------------------------------------------------

    def search_locations(self, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.casefold()

        return [
            location
            for location in self.list_locations()
            if keyword in location.casefold()
        ]

    # --------------------------------------------------
    # FILTER LOCATIONS BY WEATHER
    # --------------------------------------------------

    def find_locations_by_weather(self, weather):

        if not isinstance(weather, str):
            return []

        results = []

        for location in self.list_locations():

            profile = self.get_location_profile(location)

            if (
                profile
                and profile["environment"]["weather"].casefold()
                == weather.casefold()
            ):
                results.append(location)

        return results

    # --------------------------------------------------
    # CLEAR CASE WORLD
    # --------------------------------------------------

    def remove_case_world(self, case_id):

        if case_id not in self._world_history:
            return False

        del self._world_history[case_id]

        return True

    # --------------------------------------------------
    # GET WORLD COUNT
    # --------------------------------------------------

    def get_world_count(self):

        return len(self._world_history)

    # --------------------------------------------------
    # CLEAR WORLD HISTORY
    # --------------------------------------------------

    def clear_world_history(self):

        self._world_history.clear()

        return True
