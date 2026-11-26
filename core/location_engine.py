
class LocationEngine:

    def __init__(self):
        self.case_locations = {}

    def add_location(
        self, case_id, location_name,
        description, location_type="General"
    ):
        if not all([case_id, location_name, description]):
            raise ValueError("All fields are required.")

        if case_id not in self.case_locations:
            self.case_locations[case_id] = {}

        if location_name in self.case_locations[case_id]:
            raise ValueError("Location already exists.")

        self.case_locations[case_id][location_name] = {
            "description": description,
            "type": location_type,
            "investigated": False
        }

        return True

    def investigate_location(self, case_id, location_name):
        locations = self.case_locations.get(case_id, {})

        if location_name not in locations:
            return False

        locations[location_name]["investigated"] = True
        return True

    def get_locations(self, case_id):
        locations = self.case_locations.get(case_id, {})
        return {
            name: details.copy()
            for name, details in locations.items()
        }

    def get_investigated_locations(self, case_id):
        locations = self.get_locations(case_id)
        return {
            name: details
            for name, details in locations.items()
            if details["investigated"]
        }

    def count_locations(self, case_id):
        return len(self.case_locations.get(case_id, {}))
