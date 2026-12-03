import pytest

from core.solution_engine import SolutionEngine
from core.notification_engine import NotificationEngine


def test_invalid_solution():

    engine = SolutionEngine()

    with pytest.raises(ValueError):
        engine.register_solution(
            "CASE-01",
            "",
            ["Fingerprint"]
        )


def test_duplicate_solution():

    engine = SolutionEngine()

    engine.register_solution(
        "CASE-01",
        "Correct solution",
        ["Fingerprint"]
    )

    with pytest.raises(ValueError):
        engine.register_solution(
            "CASE-01",
            "Another solution",
            ["Key"]
        )


def test_missing_notification():

    engine = NotificationEngine()

    assert engine.get_notifications("UNKNOWN") == []
    assert engine.get_unread_count("UNKNOWN") == 0
