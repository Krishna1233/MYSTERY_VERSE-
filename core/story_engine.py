
class StoryEngine:

    def generate_story(self, case):

        title = case.get("title", "Unknown Mystery")
        description = case.get("description", "")
        location = case.get("location", "Unknown Location")
        suspects = case.get("suspects", [])
        evidence = case.get("evidence", [])

        story = {
            "title": title,
            "opening": (
                f"A mysterious incident has occurred at "
                f"{location}. {description}"
            ),
            "suspect_introduction": [
                f"{suspect} is connected to this mystery."
                for suspect in suspects
            ],
            "evidence_discovery": [
                f"Investigation reveals: {clue}"
                for clue in evidence
            ],
            "closing": (
                "The truth is waiting to be discovered. "
                "Continue your investigation."
            )
        }

        return story
