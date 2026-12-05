
from copy import deepcopy
from datetime import datetime, timezone


class TimelineEngine:

    def __init__(self):
        self.events = []

    def _validate_event(self, event_id, time, description, person=None):

        if not isinstance(event_id, str) or not event_id.strip():
            raise ValueError("Event ID is required.")

        if not isinstance(time, (str, int, float, datetime)):
            raise TypeError("Invalid event time.")

        if isinstance(time, str) and not time.strip():
            raise ValueError("Time cannot be empty.")

        if isinstance(time, float) and not float("-inf") < time < float("inf"):
            raise ValueError("Time must be finite.")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Event description is required.")

        if person is not None and (
            not isinstance(person, str) or not person.strip()
        ):
            raise ValueError("Person must be a non-empty string or None.")

    def _sort_key(self, event):

        value = event["time"]

        if isinstance(value, datetime):
            if value.tzinfo is None:
                value = value.replace(tzinfo=timezone.utc)
            return (0, value.timestamp())

        if isinstance(value, (int, float)):
            return (0, float(value))

        try:
            parsed = datetime.fromisoformat(
                value.replace("Z", "+00:00")
            )

            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)

            return (0, parsed.timestamp())

        except ValueError:
            return (1, value.casefold())

    def add_event(self, event_id, time, description, person=None):

        self._validate_event(event_id, time, description, person)

        event_id = event_id.strip()

        if any(
            event["event_id"] == event_id
            for event in self.events
        ):
            raise ValueError("Event ID already exists.")

        event = {
            "event_id": event_id,
            "time": time,
            "description": description.strip(),
            "person": person.strip() if person else None
        }

        self.events.append(event)

        return deepcopy(event)

    def get_timeline(self):

        return sorted(
            deepcopy(self.events),
            key=self._sort_key
        )

    def find_person_events(self, person):

        if not isinstance(person, str) or not person.strip():
            return []

        return [
            deepcopy(event)
            for event in self.get_timeline()
            if event["person"] is not None
            and event["person"].casefold() == person.strip().casefold()
        ]

    def find_event(self, event_id):

        if not isinstance(event_id, str):
            return None

        for event in self.events:
            if event["event_id"] == event_id.strip():
                return deepcopy(event)

        return None

    def search_events(self, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.strip().casefold()

        return [
            deepcopy(event)
            for event in self.get_timeline()
            if keyword in event["description"].casefold()
            or (
                event["person"] is not None
                and keyword in event["person"].casefold()
            )
        ]

    def remove_event(self, event_id):

        if not isinstance(event_id, str):
            return False

        for index, event in enumerate(self.events):
            if event["event_id"] == event_id.strip():
                del self.events[index]
                return True

        return False

    def get_event_count(self):
        return len(self.events)

    def get_timeline_summary(self):

        timeline = self.get_timeline()

        return {
            "total_events": len(timeline),
            "people_involved": sorted({
                event["person"]
                for event in timeline
                if event["person"] is not None
            }),
            "first_event": timeline[0] if timeline else None,
            "last_event": timeline[-1] if timeline else None
        }

    def clear_timeline(self):

        self.events.clear()
        return True
