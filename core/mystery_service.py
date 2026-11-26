
from core.dynamic_case_generator import DynamicCaseGenerator
from core.character_engine import CharacterEngine
from core.validation_engine import ValidationEngine
from core.suspect_engine import SuspectEngine
from core.timeline_engine import TimelineEngine
from core.story_engine import StoryEngine
from core.logic_engine import LogicEngine
from core.investigation_engine import InvestigationEngine
from core.decision_engine import DecisionEngine
from core.twist_engine import TwistEngine
from core.difficulty_engine import DifficultyEngine
from core.world_engine import WorldEngine
from core.memory_engine import MemoryEngine
from core.security_engine import SecurityEngine
from core.clue_engine import ClueEngine
from core.interview_engine import InterviewEngine
from core.event_engine import EventEngine
from core.location_engine import LocationEngine
from core.pattern_engine import PatternEngine
from core.report_engine import ReportEngine
from core.risk_engine import RiskEngine
from core.notification_engine import NotificationEngine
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
