
from core.mystery_engine import MysteryEngine
from core.case_generator import CaseGenerator
from core.evidence_engine import EvidenceEngine
from core.solution_engine import SolutionEngine


class MysteryService:

    def __init__(self):
        self.case_generator = CaseGenerator()
        self.mystery_engine = MysteryEngine()
        self.evidence_engine = EvidenceEngine()
        self.solution_engine = SolutionEngine()

    def create_case(self):

        case = self.case_generator.generate_case()

        self.mystery_engine.register_case(case)

        return case

    def get_case(self, case_id):

        return self.mystery_engine.get_case(case_id)

    def analyze_case_evidence(self, case_id):

        case = self.get_case(case_id)

        if not case:
            return None

        return self.evidence_engine.analyze_evidence(
            case.evidence
        )

    def register_solution(
        self, case_id, solution, required_evidence
    ):

        case = self.get_case(case_id)

        if not case:
            return False

        return self.solution_engine.register_solution(
            case_id, solution, required_evidence
        )

    def verify_solution(self, case_id, collected_evidence):

        return self.solution_engine.verify_investigation(
            case_id, collected_evidence
        )
