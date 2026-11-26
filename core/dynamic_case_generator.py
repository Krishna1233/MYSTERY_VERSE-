
import random
import uuid

from core.mystery_engine import MysteryCase
from core.mystery_data import MYSTERY_BLUEPRINTS


class DynamicCaseGenerator:

    def generate_case(self):

        blueprint = random.choice(MYSTERY_BLUEPRINTS)

        return MysteryCase(
            case_id=str(uuid.uuid4()),
            title=blueprint["case_type"],
            description=blueprint["incident"],
            location=blueprint["location"],
            suspects=blueprint["suspects"].copy(),
            evidence=blueprint["evidence"].copy(),
            solution=blueprint["solution"]
        )
