
from copy import deepcopy
from datetime import datetime, timezone


class LocationEngine:

    def __init__(self):
        self.case_locations = {}

    def add_location(
        self, case_id, location_name,
        description, location_type="General"
    ):

        fields = {
            "case_id": case_id,
            "location_name": location_name,
            "description": description,
            "location_type": location_type
        }

        for name, value in fields.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{name} must be a non-empty string."
                )

        case_id = case_id.strip()
        location_name = location_name.strip()
        description = description.strip()
        location_type = location_type.strip()

        if case_id not in self.case_locations:
            self.case_locations[case_id] = {}

        if location_name.casefold() in {
            name.casefold()
            for name in self.case_locations[case_id]
        }:
            raise ValueError("Location already exists.")

        self.case_locations[case_id][location_name] = {
            "description": description,
            "type": location_type,
            "investigated": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "investigated_at": None,
            "notes": []
        }

        return True

    def investigate_location(self, case_id, location_name):

        locations = self.case_locations.get(case_id, {})

        if location_name not in locations:
            return False

        location = locations[location_name]

        if not location["investigated"]:
            location["investigated"] = True
            location["investigated_at"] = (
                datetime.now(timezone.utc).isoformat()
            )

        return True

    def get_locations(self, case_id):

        return deepcopy(
            self.case_locations.get(case_id, {})
        )

    def get_investigated_locations(self, case_id):

        locations = self.get_locations(case_id)

        return {
            name: details
            for name, details in locations.items()
            if details["investigated"]
        }

    def count_locations(self, case_id):

        return len(
            self.case_locations.get(case_id, {})
        )

    def get_location(self, case_id, location_name):

        location = self.case_locations.get(
            case_id, {}
        ).get(location_name)

        return deepcopy(location) if location else None

    def search_locations(self, case_id, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return {}

        keyword = keyword.strip().casefold()

        return {
            name: details
            for name, details in self.get_locations(case_id).items()
            if keyword in (
                name + " " + details["description"] + " "
                + details["type"]
            ).casefold()
        }

    def get_locations_by_type(self, case_id, location_type):

        if not isinstance(location_type, str):
            return {}

        return {
            name: details
            for name, details in self.get_locations(case_id).items()
            if details["type"].casefold()
            == location_type.strip().casefold()
        }

    def add_investigation_note(
        self, case_id, location_name, note
    ):

        if not isinstance(note, str) or not note.strip():
            raise ValueError("Note cannot be empty.")

        location = self.case_locations.get(
            case_id, {}
        ).get(location_name)

        if location is None:
            return False

        location["notes"].append({
            "note": note.strip(),
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

        return True

    def remove_location(self, case_id, location_name):

        locations = self.case_locations.get(case_id)

        if not locations or location_name not in locations:
            return False

        del locations[location_name]

        if not locations:
            del self.case_locations[case_id]

        return True

    def get_location_statistics(self, case_id):

        locations = self.get_locations(case_id)

        investigated = sum(
            1 for item in locations.values()
            if item["investigated"]
        )

        return {
            "total": len(locations),
            "investigated": investigated,
            "pending": len(locations) - investigated
        }

    def clear_locations(self, case_id):

        if case_id not in self.case_locations:
            return False

        del self.case_locations[case_id]
        return True
