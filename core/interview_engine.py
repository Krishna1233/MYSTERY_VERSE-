
class InterviewEngine:

    def __init__(self):
        self.interviews = {}

    def record_answer(
        self, case_id, suspect, question, answer
    ):
        if not all([
            case_id, suspect, question, answer
        ]):
            raise ValueError("All fields are required.")

        if case_id not in self.interviews:
            self.interviews[case_id] = {}

        if suspect not in self.interviews[case_id]:
            self.interviews[case_id][suspect] = []

        entry = {
            "question": question,
            "answer": answer
        }

        self.interviews[case_id][suspect].append(entry)
        return True

    def get_interview(self, case_id, suspect):
        case_data = self.interviews.get(case_id, {})
        return [
            item.copy()
            for item in case_data.get(suspect, [])
        ]

    def get_all_interviews(self, case_id):
        case_data = self.interviews.get(case_id, {})
        return {
            suspect: [item.copy() for item in answers]
            for suspect, answers in case_data.items()
        }

    def compare_answers(
        self, case_id, suspect, question
    ):
        answers = self.get_interview(case_id, suspect)

        matching = [
            item["answer"]
            for item in answers
            if item["question"].strip().lower()
            == question.strip().lower()
        ]

        return {
            "suspect": suspect,
            "question": question,
            "answers": matching,
            "consistent": (
                len(set(
                    answer.strip().lower()
                    for answer in matching
                )) <= 1
            )
        }
