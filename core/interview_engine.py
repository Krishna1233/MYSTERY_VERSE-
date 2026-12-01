
from copy import deepcopy
from datetime import datetime, timezone


class InterviewEngine:

    def __init__(self):
        self.interviews = {}

    def record_answer(
        self, case_id, suspect, question, answer
    ):

        fields = {
            "case_id": case_id,
            "suspect": suspect,
            "question": question,
            "answer": answer
        }

        for field_name, value in fields.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{field_name} must be a non-empty string."
                )

        case_id = case_id.strip()
        suspect = suspect.strip()
        question = question.strip()
        answer = answer.strip()

        if len(question) > 2000 or len(answer) > 2000:
            raise ValueError("Question or answer is too long.")

        if case_id not in self.interviews:
            self.interviews[case_id] = {}

        if suspect not in self.interviews[case_id]:
            self.interviews[case_id][suspect] = []

        entry = {
            "question": question,
            "answer": answer,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

        self.interviews[case_id][suspect].append(entry)

        return True

    def get_interview(self, case_id, suspect):

        case_data = self.interviews.get(case_id, {})

        return deepcopy(
            case_data.get(suspect, [])
        )

    def get_all_interviews(self, case_id):

        return deepcopy(
            self.interviews.get(case_id, {})
        )

    def compare_answers(
        self, case_id, suspect, question
    ):

        if not isinstance(question, str):
            raise ValueError("Question must be a string.")

        answers = self.get_interview(case_id, suspect)

        matching = [
            item["answer"]
            for item in answers
            if item["question"].strip().casefold()
            == question.strip().casefold()
        ]

        normalized = {
            answer.strip().casefold()
            for answer in matching
        }

        return {
            "suspect": suspect,
            "question": question,
            "answers": matching,
            "consistent": len(normalized) <= 1,
            "contradiction_found": len(normalized) > 1
        }

    def get_suspects(self, case_id):

        return list(
            self.interviews.get(case_id, {}).keys()
        )

    def get_interview_count(self, case_id, suspect=None):

        case_data = self.interviews.get(case_id, {})

        if suspect is not None:
            return len(case_data.get(suspect, []))

        return sum(
            len(entries)
            for entries in case_data.values()
        )

    def search_interviews(self, case_id, keyword):

        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.strip().casefold()
        results = []

        case_data = self.interviews.get(case_id, {})

        for suspect, entries in case_data.items():

            for entry in entries:

                searchable = (
                    entry["question"] + " " + entry["answer"]
                ).casefold()

                if keyword in searchable:
                    results.append({
                        "suspect": suspect,
                        **deepcopy(entry)
                    })

        return results

    def get_contradictions(self, case_id):

        case_data = self.interviews.get(case_id, {})
        contradictions = []

        for suspect, entries in case_data.items():

            questions = {}

            for entry in entries:
                key = entry["question"].strip().casefold()

                questions.setdefault(key, {
                    "question": entry["question"],
                    "answers": []
                })

                questions[key]["answers"].append(
                    entry["answer"]
                )

            for question_data in questions.values():

                unique_answers = {
                    answer.strip().casefold()
                    for answer in question_data["answers"]
                }

                if len(unique_answers) > 1:
                    contradictions.append({
                        "suspect": suspect,
                        "question": question_data["question"],
                        "answers": question_data["answers"]
                    })

        return contradictions

    def remove_interview(self, case_id, suspect):

        case_data = self.interviews.get(case_id)

        if not case_data or suspect not in case_data:
            return False

        del case_data[suspect]

        if not case_data:
            del self.interviews[case_id]

        return True

    def clear_case_interviews(self, case_id):

        if case_id not in self.interviews:
            return False

        del self.interviews[case_id]
        return True
