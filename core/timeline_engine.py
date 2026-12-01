
from copy import deepcopy
from datetime import datetime


class TimelineEngine:

    def __init__(self):
        self.events = []

    def _validate_event(self, event_id, time, description, person=None):

        if event_id is None or not str(event_id).strip():
            raise ValueError("Event ID is required.")

        if not isinstance(time, (str, int, float, datetime)):
            raise TypeError("Time must be a string, number or datetime.")

        if isinstance(time, str) and not time.strip():
            raise ValueError("Time cannot be empty.")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Event description is required.")

        if person is not None and not isinstance(person, str):
            raise TypeError("Person must be a string or None.")

    def _sort_key(self, event):

        value = event["time"]

        if isinstance(value, datetime):
            return (0, value.timestamp())

        if isinstance(value, (int, float)):
            return (0, float(value))

        try:
            parsed = datetime.fromisoformat(
                value.replace("Z", "+00:00")
            )

            return (0, parsed.timestamp())

        except ValueError:
            return (1, str(value).casefold())

    def add_event(self, event_id, time, description, person=None):

        self._validate_event(
            event_id,
            time,
            description,
            person
        )

        if any(
            event["event_id"] == event_id
            for event in self.events
        ):
            raise ValueError("Event ID already exists.")

        event = {
            "event_id": event_id,
            "time": time,
            "description": description.strip(),
            "person": person
        }

        self.events.append(event)

        return deepcopy(event)

    def get_timeline(self):

        return sorted(
            deepcopy(self.events),
            key=self._sort_key
        )

    def find_person_events(self, person):

        return [
            deepcopy(event)
            for event in self.get_timeline()
            if event["person"] == person
        ]

    def find_event(self, event_id):

        for event in self.events:

            if event["event_id"] == event_id:
                return deepcopy(event)

        return None

    def search_events(self, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.casefold()

        return [
            deepcopy(event)
            for event in self.get_timeline()
            if keyword in event["description"].casefold()
            or keyword in str(event["person"]).casefold()
        ]

    def remove_event(self, event_id):

        for index, event in enumerate(self.events):

            if event["event_id"] == event_id:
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

