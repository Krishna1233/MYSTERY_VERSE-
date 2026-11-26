
from datetime import datetime, timezone


class MemoryEngine:

    def __init__(self):
        self.case_memories = {}

    def remember(self, case_id, event_type, details):

        if case_id not in self.case_memories:
            self.case_memories[case_id] = []

        memory = {
            "event_type": event_type,
            "details": details,
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.case_memories[case_id].append(memory)

        return True

    def recall(self, case_id):

        return self.case_memories.get(
            case_id, []
        ).copy()

    def get_memory_count(self, case_id):

        return len(
            self.case_memories.get(case_id, [])
        )

    def clear_memory(self, case_id):

        if case_id not in self.case_memories:
            return False

        del self.case_memories[case_id]
        return True
