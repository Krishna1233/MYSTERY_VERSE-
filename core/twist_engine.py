
import random


class TwistEngine:

    TWISTS = [
        "A trusted character is hiding an important secret.",
        "A key piece of evidence was deliberately misplaced.",
        "Two suspects have an undisclosed connection.",
        "The apparent motive was only a distraction.",
        "An unexpected witness reveals new information.",
        "The incident has a second hidden explanation."
    ]

    def generate_twist(self, used_twists=None):

        used_twists = used_twists or []

        available = [
            twist for twist in self.TWISTS
            if twist not in used_twists
        ]

        if not available:
            return None

        return random.choice(available)
