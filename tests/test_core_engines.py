```python
from importlib import import_module


def test_all_core_engines_import():

    engines = [
        "dynamic_case_generator",
        "character_engine",
        "validation_engine",
        "suspect_engine",
        "timeline_engine",
        "story_engine",
        "logic_engine",
        "investigation_engine",
        "decision_engine",
        "twist_engine",
        "difficulty_engine",
        "world_engine",
        "memory_engine",
        "security_engine",
        "clue_engine",
        "interview_engine",
        "event_engine",
        "location_engine",
        "pattern_engine",
        "report_engine",
        "risk_engine",
        "notification_engine",
        "mystery_engine",
        "evidence_engine",
        "solution_engine"
    ]

    for engine in engines:
        module = import_module(f"core.{engine}")
        assert module is not None

    print("ALL CORE ENGINE IMPORTS PASSED")
```