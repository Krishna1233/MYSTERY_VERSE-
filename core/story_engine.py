
from copy import deepcopy


class StoryEngine:

    def __init__(self):
        self._story_history = {}
        self._interactive_sessions = {}

    # --------------------------------------------------
    # CASE VALIDATION
    # --------------------------------------------------

    def validate_case(self, case):

        if not isinstance(case, dict):
            return {
                "valid": False,
                "message": "Case must be a dictionary."
            }

        title = case.get("title")
        description = case.get("description", "")
        location = case.get("location", "Unknown Location")
        suspects = case.get("suspects", [])
        evidence = case.get("evidence", [])

        if not isinstance(title, str) or not title.strip():
            return {
                "valid": False,
                "message": "A valid case title is required."
            }

        if not isinstance(description, str):
            return {
                "valid": False,
                "message": "Description must be a string."
            }

        if not isinstance(location, str):
            return {
                "valid": False,
                "message": "Location must be a string."
            }

        if not isinstance(suspects, (list, tuple)):
            return {
                "valid": False,
                "message": "Suspects must be a list or tuple."
            }

        if not isinstance(evidence, (list, tuple)):
            return {
                "valid": False,
                "message": "Evidence must be a list or tuple."
            }

        for item in suspects:
            if not isinstance(item, str) or not item.strip():
                return {
                    "valid": False,
                    "message": "Invalid suspect name."
                }

        for item in evidence:
            if not isinstance(item, str) or not item.strip():
                return {
                    "valid": False,
                    "message": "Invalid evidence description."
                }

        return {
            "valid": True,
            "message": "Case validation successful."
        }

    # --------------------------------------------------
    # BASIC STORY GENERATION
    # --------------------------------------------------

    def generate_story(self, case):

        validation = self.validate_case(case)

        if not validation["valid"]:
            raise ValueError(validation["message"])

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

        case_id = case.get("case_id")

        if case_id:
            self._story_history[case_id] = deepcopy(story)

        return story

    # --------------------------------------------------
    # CHAPTER GENERATION
    # --------------------------------------------------

    def generate_chapters(self, case):

        story = self.generate_story(case)

        chapters = [
            {
                "chapter": 1,
                "title": "The Incident",
                "content": story["opening"]
            }
        ]

        for index, introduction in enumerate(
            story["suspect_introduction"],
            start=2
        ):
            chapters.append({
                "chapter": index,
                "title": f"Suspect {index - 1}",
                "content": introduction
            })

        evidence_start = len(chapters) + 1

        for index, discovery in enumerate(
            story["evidence_discovery"],
            start=evidence_start
        ):
            chapters.append({
                "chapter": index,
                "title": f"Evidence Discovery {index - evidence_start + 1}",
                "content": discovery
            })

        chapters.append({
            "chapter": len(chapters) + 1,
            "title": "The Investigation Continues",
            "content": story["closing"]
        })

        return chapters

    # --------------------------------------------------
    # INTERACTIVE STORY SYSTEM
    # --------------------------------------------------

    def start_interactive_story(self, case_id, case):

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("Valid case ID is required.")

        validation = self.validate_case(case)

        if not validation["valid"]:
            raise ValueError(validation["message"])

        if case_id in self._interactive_sessions:
            raise ValueError("Interactive story already exists.")

        story = self.generate_story(case)

        self._interactive_sessions[case_id] = {
            "case_id": case_id,
            "title": story["title"],
            "story": deepcopy(story),
            "case_data": deepcopy(case),
            "current_stage": "opening",
            "decisions": [],
            "ending": None,
            "completed": False,
            "triggered_twists": []
        }

        return self.get_interactive_status(case_id)

    def get_available_choices(self, case_id):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return []

        if session["completed"]:
            return []

        case = session["case_data"]

        configured_choices = case.get("story_choices", {})

        stage = session["current_stage"]

        if isinstance(configured_choices, dict):
            choices = configured_choices.get(stage)

            if choices is not None:
                return deepcopy(choices)

        default_choices = {
            "opening": [
                {
                    "id": "inspect_scene",
                    "text": "Inspect the crime scene.",
                    "next_stage": "investigation"
                },
                {
                    "id": "question_suspects",
                    "text": "Question the suspects.",
                    "next_stage": "interrogation"
                }
            ],

            "investigation": [
                {
                    "id": "analyze_evidence",
                    "text": "Analyze the available evidence.",
                    "next_stage": "conclusion"
                },
                {
                    "id": "revisit_scene",
                    "text": "Revisit the crime scene.",
                    "next_stage": "interrogation"
                }
            ],

            "interrogation": [
                {
                    "id": "confront_suspect",
                    "text": "Confront a suspicious character.",
                    "next_stage": "conclusion"
                },
                {
                    "id": "review_clues",
                    "text": "Review all collected clues.",
                    "next_stage": "investigation"
                }
            ]
        }

        return deepcopy(
            default_choices.get(stage, [])
        )

    def make_choice(self, case_id, choice_id):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return {
                "success": False,
                "message": "Interactive story not found."
            }

        if session["completed"]:
            return {
                "success": False,
                "message": "Story is already completed."
            }

        if not isinstance(choice_id, str) or not choice_id.strip():
            return {
                "success": False,
                "message": "Valid choice ID is required."
            }

        choices = self.get_available_choices(case_id)

        selected = next(
            (
                choice for choice in choices
                if isinstance(choice, dict)
                and choice.get("id") == choice_id
            ),
            None
        )

        if selected is None:
            return {
                "success": False,
                "message": "Invalid choice."
            }

        next_stage = selected.get("next_stage")

        if not isinstance(next_stage, str) or not next_stage.strip():
            return {
                "success": False,
                "message": "Choice has an invalid next stage."
            }

        decision = {
            "stage": session["current_stage"],
            "choice_id": selected["id"],
            "choice_text": selected.get("text", ""),
            "next_stage": next_stage
        }

        session["decisions"].append(decision)

        session["current_stage"] = next_stage

        if selected.get("ending") is not None:
            if not isinstance(selected["ending"], str):
                return {
                    "success": False,
                    "message": "Invalid story ending."
                }

            session["ending"] = selected["ending"]
            session["completed"] = True

        return {
            "success": True,
            "message": "Choice recorded successfully.",
            "decision": deepcopy(decision),
            "current_stage": session["current_stage"],
            "completed": session["completed"]
        }

    # --------------------------------------------------
    # STORY ENDINGS
    # --------------------------------------------------

    def complete_story(self, case_id, ending):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return False

        if session["completed"]:
            return False

        if not isinstance(ending, str) or not ending.strip():
            return False

        session["ending"] = ending.strip()
        session["completed"] = True

        return True

    def get_story_ending(self, case_id):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return None

        if not session["completed"]:
            return None

        return session["ending"]

    # --------------------------------------------------
    # CHARACTER DIALOGUE
    # --------------------------------------------------

    def get_character_dialogue(self, case, character_name):

        if not isinstance(case, dict):
            return None

        if not isinstance(character_name, str):
            return None

        dialogues = case.get("dialogues", {})

        if not isinstance(dialogues, dict):
            return None

        dialogue = dialogues.get(character_name)

        if dialogue is None:
            return None

        return deepcopy(dialogue)

    # --------------------------------------------------
    # PLOT TWISTS
    # --------------------------------------------------

    def trigger_plot_twist(self, case_id, twist_id):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return None

        if not isinstance(twist_id, str) or not twist_id.strip():
            return None

        case = session["case_data"]

        twists = case.get("plot_twists", [])

        if not isinstance(twists, list):
            return None

        if twist_id in session["triggered_twists"]:
            return None

        for twist in twists:

            if not isinstance(twist, dict):
                continue

            if twist.get("id") == twist_id:

                session["triggered_twists"].append(twist_id)

                return deepcopy(twist)

        return None

    # --------------------------------------------------
    # DECISION HISTORY
    # --------------------------------------------------

    def get_decision_history(self, case_id):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return []

        return deepcopy(session["decisions"])

    # --------------------------------------------------
    # INTERACTIVE STATUS
    # --------------------------------------------------

    def get_interactive_status(self, case_id):

        session = self._interactive_sessions.get(case_id)

        if session is None:
            return None

        return {
            "case_id": session["case_id"],
            "title": session["title"],
            "current_stage": session["current_stage"],
            "decision_count": len(session["decisions"]),
            "completed": session["completed"],
            "ending": session["ending"],
            "available_choices": self.get_available_choices(case_id)
        }

    # --------------------------------------------------
    # STORY SUMMARY
    # --------------------------------------------------

    def get_story_summary(self, story):

        if not isinstance(story, dict):
            raise ValueError("A valid story dictionary is required.")

        return {
            "title": story.get("title", ""),
            "opening": story.get("opening", ""),
            "suspect_count": len(
                story.get("suspect_introduction", [])
            ),
            "evidence_count": len(
                story.get("evidence_discovery", [])
            ),
            "closing": story.get("closing", "")
        }

    # --------------------------------------------------
    # STORY HISTORY
    # --------------------------------------------------

    def get_story(self, case_id):

        story = self._story_history.get(case_id)

        if story is None:
            return None

        return deepcopy(story)

    def get_story_count(self):

        return len(self._story_history)

    def remove_story(self, case_id):

        if case_id not in self._story_history:
            return False

        del self._story_history[case_id]

        return True

    def clear_story_history(self):

        self._story_history.clear()

        return True

    def remove_interactive_story(self, case_id):

        if case_id not in self._interactive_sessions:
            return False

        del self._interactive_sessions[case_id]

        return True

    def clear_interactive_stories(self):

        self._interactive_sessions.clear()

        return True
