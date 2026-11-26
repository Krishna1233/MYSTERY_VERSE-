
from datetime import datetime, timezone


class EventEngine:

    def __init__(self):
        self.case_events = {}

    def add_event(
        self, case_id, event_type,
        description, timestamp=None
    ):
        if not all([case_id, event_type, description]):
            raise ValueError("All fields are required.")

        if case_id not in self.case_events:
            self.case_events[case_id] = []

        event = {
            "event_id": len(self.case_events[case_id]) + 1,
            "event_type": event_type,
            "description": description,
            "timestamp": timestamp or datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.case_events[case_id].append(event)
        return event.copy()

    def get_events(self, case_id):
        return [
            event.copy()
            for event in self.case_events.get(case_id, [])
        ]

    def get_event_history(self, case_id):
        events = self.get_events(case_id)
        return sorted(
            events,
            key=lambda event: event["timestamp"]
        )

    def count_events(self, case_id):
        return len(self.case_events.get(case_id, []))

    def clear_events(self, case_id):
        if case_id not in self.case_events:
            return False

        del self.case_events[case_id]
        return True
