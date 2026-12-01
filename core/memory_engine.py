
from datetime import datetime, timezone
from copy import deepcopy


class MemoryEngine:

    def __init__(self):
        self.case_memories = {}

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    def _valid_case_id(self, case_id):

        return (
            isinstance(case_id, str)
            and bool(case_id.strip())
        )

    # --------------------------------------------------
    # REMEMBER EVENT
    # --------------------------------------------------

    def remember(self, case_id, event_type, details):

        if not self._valid_case_id(case_id):
            return False

        if not isinstance(event_type, str) or not event_type.strip():
            return False

        if details is None:
            return False

        if case_id not in self.case_memories:
            self.case_memories[case_id] = []

        memory = {
            "memory_id": (
                f"MEM-{len(self.case_memories[case_id]) + 1:04d}"
            ),
            "event_type": event_type.strip(),
            "details": deepcopy(details),
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.case_memories[case_id].append(memory)

        return True

    # --------------------------------------------------
    # RECALL ALL MEMORIES
    # --------------------------------------------------

    def recall(self, case_id):

        return deepcopy(
            self.case_memories.get(case_id, [])
        )

    # --------------------------------------------------
    # GET MEMORY COUNT
    # --------------------------------------------------

    def get_memory_count(self, case_id):

        return len(
            self.case_memories.get(case_id, [])
        )

    # --------------------------------------------------
    # SEARCH MEMORY
    # --------------------------------------------------

    def search_memory(self, case_id, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.casefold()

        results = []

        for memory in self.case_memories.get(case_id, []):

            searchable_text = (
                str(memory["event_type"])
                + " "
                + str(memory["details"])
            ).casefold()

            if keyword in searchable_text:
                results.append(deepcopy(memory))

        return results

    # --------------------------------------------------
    # FILTER BY EVENT TYPE
    # --------------------------------------------------

    def get_memories_by_type(self, case_id, event_type):

        if not isinstance(event_type, str):
            return []

        return [
            deepcopy(memory)
            for memory in self.case_memories.get(case_id, [])
            if memory["event_type"].casefold()
            == event_type.casefold()
        ]

    # --------------------------------------------------
    # GET LATEST MEMORY
    # --------------------------------------------------

    def get_latest_memory(self, case_id):

        memories = self.case_memories.get(case_id, [])

        if not memories:
            return None

        return deepcopy(memories[-1])

    # --------------------------------------------------
    # GET MEMORY BY ID
    # --------------------------------------------------

    def get_memory(self, case_id, memory_id):

        for memory in self.case_memories.get(case_id, []):

            if memory["memory_id"] == memory_id:
                return deepcopy(memory)

        return None

    # --------------------------------------------------
    # REMOVE MEMORY
    # --------------------------------------------------

    def remove_memory(self, case_id, memory_id):

        memories = self.case_memories.get(case_id)

        if not memories:
            return False

        for index, memory in enumerate(memories):

            if memory["memory_id"] == memory_id:

                del memories[index]
                return True

        return False

    # --------------------------------------------------
    # MEMORY SUMMARY
    # --------------------------------------------------

    def get_memory_summary(self, case_id):

        memories = self.case_memories.get(case_id, [])

        event_types = {}

        for memory in memories:

            event_type = memory["event_type"]

            event_types[event_type] = (
                event_types.get(event_type, 0) + 1
            )

        return {
            "case_id": case_id,
            "total_memories": len(memories),
            "event_types": event_types,
            "latest_memory": (
                deepcopy(memories[-1])
                if memories else None
            )
        }

    # --------------------------------------------------
    # CLEAR CASE MEMORY
    # --------------------------------------------------

    def clear_memory(self, case_id):

        if case_id not in self.case_memories:
            return False

        del self.case_memories[case_id]

        return True

    # --------------------------------------------------
    # CLEAR ALL MEMORIES
    # --------------------------------------------------

    def clear_all_memories(self):

        self.case_memories.clear()

        return True

    # --------------------------------------------------
    # GET TOTAL MEMORY COUNT
    # --------------------------------------------------

    def get_total_memory_count(self):

        return sum(
            len(memories)
            for memories in self.case_memories.values()
        )

    # --------------------------------------------------
    # CHECK CASE MEMORY
    # --------------------------------------------------

    def has_memory(self, case_id):

        return bool(
            self.case_memories.get(case_id)
        )
