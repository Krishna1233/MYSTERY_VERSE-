
class TimelineEngine:

    def __init__(self):
        self.events = []

    def add_event(self, event_id, time, description, person=None):
        event = {
            "event_id": event_id,
            "time": time,
            "description": description,
            "person": person
        }
        self.events.append(event)
        return event

    def get_timeline(self):
        return sorted(self.events, key=lambda event: event["time"])

    def find_person_events(self, person):
        return [
            event for event in self.get_timeline()
            if event["person"] == person
        ]

    def clear_timeline(self):
        self.events.clear()
        return True
