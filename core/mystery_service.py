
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
from core.evidence_engine import EvidenceEngine
from core.solution_engine import SolutionEngine


class MysteryService:

    def __init__(self):
        self.dynamic_case_generator = DynamicCaseGenerator()
        self.mystery_engine = MysteryEngine()
        self.evidence_engine = EvidenceEngine()
        self.solution_engine = SolutionEngine()

        self.character_engine = CharacterEngine()
        self.validation_engine = ValidationEngine()
        self.suspect_engine = SuspectEngine()
        self.timeline_engine = TimelineEngine()
        self.story_engine = StoryEngine()
        self.logic_engine = LogicEngine()
        self.investigation_engine = InvestigationEngine()
        self.decision_engine = DecisionEngine()
        self.twist_engine = TwistEngine()
        self.difficulty_engine = DifficultyEngine()
        self.world_engine = WorldEngine()
        self.memory_engine = MemoryEngine()
        self.security_engine = SecurityEngine()
        self.clue_engine = ClueEngine()
        self.interview_engine = InterviewEngine()
        self.event_engine = EventEngine()
        self.location_engine = LocationEngine()
        self.pattern_engine = PatternEngine()
        self.report_engine = ReportEngine()
        self.risk_engine = RiskEngine()
        self.notification_engine = NotificationEngine()

    def create_case(self):
        case = self.dynamic_case_generator.generate_case()

        self.mystery_engine.register_case(case)

        self.solution_engine.register_solution(
            case.case_id,
            case.solution,
            case.evidence
        )

        self.memory_engine.remember(
            case.case_id,
            "Case Created",
            "Dynamic mystery case generated."
        )

        return case

    def create_dynamic_case(self):
        return self.create_case()

    def get_case(self, case_id):
        return self.mystery_engine.get_case(case_id)

    def analyze_case_evidence(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return None

        return self.evidence_engine.analyze_evidence(
            case.evidence
        )

    def generate_story(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return None

        case_data = {
            "title": case.title,
            "description": case.description,
            "location": case.location,
            "suspects": case.suspects,
            "evidence": case.evidence
        }

        return self.story_engine.generate_story(case_data)

    def generate_characters(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return None

        return self.character_engine.generate_characters(
            case.suspects
        )

    def start_investigation(self, case_id):
        if not self.get_case(case_id):
            return False

        return self.investigation_engine.start_investigation(
            case_id
        )

    def collect_evidence(self, case_id, evidence):
        return self.investigation_engine.collect_evidence(
            case_id, evidence
        )

    def verify_solution(self, case_id, collected_evidence):
        if not self.get_case(case_id):
            return {
                "success": False,
                "message": "Case not found."
            }

        return self.solution_engine.verify_investigation(
            case_id, collected_evidence
        )

    def get_investigation_progress(self, case_id):
        return self.investigation_engine.get_progress(case_id)
