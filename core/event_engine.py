
from copy import deepcopy
from datetime import datetime, timezone


class EventEngine:

    def __init__(self):
        self.case_events = {}
        self._next_event_id = {}

    def add_event(
        self, case_id, event_type,
        description, timestamp=None
    ):

        for name, value in {
            "case_id": case_id,
            "event_type": event_type,
            "description": description
        }.items():

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{name} must be a non-empty string."
                )

        case_id = case_id.strip()
        event_type = event_type.strip()
        description = description.strip()

        if timestamp is None:
            timestamp = datetime.now(timezone.utc).isoformat()

        if not isinstance(timestamp, str) or not timestamp.strip():
            raise ValueError("Invalid timestamp.")

        try:
            datetime.fromisoformat(
                timestamp.strip().replace("Z", "+00:00")
            )
        except ValueError:
            raise ValueError("Timestamp must be a valid ISO format.")

        if case_id not in self.case_events:
            self.case_events[case_id] = []
            self._next_event_id[case_id] = 1

        event = {
            "event_id": self._next_event_id[case_id],
            "event_type": event_type,
            "description": description,
            "timestamp": timestamp.strip()
        }

        self._next_event_id[case_id] += 1
        self.case_events[case_id].append(event)

        return deepcopy(event)

    def get_events(self, case_id):

        return deepcopy(
            self.case_events.get(case_id, [])
        )

    def get_event_history(self, case_id):

        events = self.get_events(case_id)

        return sorted(
            events,
            key=lambda event: datetime.fromisoformat(
                event["timestamp"].replace("Z", "+00:00")
            )
        )

    def count_events(self, case_id):

        return len(self.case_events.get(case_id, []))

    def get_events_by_type(self, case_id, event_type):

        if not isinstance(event_type, str):
            return []

        return [
            event for event in self.get_events(case_id)
            if event["event_type"].casefold()
            == event_type.strip().casefold()
        ]

    def search_events(self, case_id, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.strip().casefold()

        return [
            event for event in self.get_events(case_id)
            if keyword in (
                event["event_type"] + " "
                + event["description"]
            ).casefold()
        ]

    def get_event(self, case_id, event_id):

        for event in self.case_events.get(case_id, []):

            if event["event_id"] == event_id:
                return deepcopy(event)

        return None

    def remove_event(self, case_id, event_id):

        events = self.case_events.get(case_id)

        if events is None:
            return False

        for index, event in enumerate(events):

            if event["event_id"] == event_id:
                del events[index]

                if not events:
                    del self.case_events[case_id]
                    self._next_event_id.pop(case_id, None)

                return True

        return False

    def get_event_summary(self, case_id):

        events = self.get_events(case_id)

        type_counts = {}

        for event in events:
            event_type = event["event_type"]
            type_counts[event_type] = (
                type_counts.get(event_type, 0) + 1
            )

        return {
            "total_events": len(events),
            "event_types": type_counts
        }

    def clear_events(self, case_id):

        if case_id not in self.case_events:
            return False

        del self.case_events[case_id]
        self._next_event_id.pop(case_id, None)

        return True
