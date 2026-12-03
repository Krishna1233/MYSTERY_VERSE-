
import time

from core.case_generator import CaseGenerator


def test_case_generation_speed():

    engine = CaseGenerator(seed=42)

    start = time.perf_counter()

    case = engine.generate_case()

    elapsed = time.perf_counter() - start

    assert case is not None
    assert elapsed < 2.0


def test_multiple_case_generation():

    engine = CaseGenerator(seed=42)

    cases = engine.generate_multiple_cases(50)

    assert len(cases) == 50


def test_unique_case_ids():

    engine = CaseGenerator(seed=42)

    cases = engine.generate_multiple_cases(50)

    ids = [case.case_id for case in cases]

    assert len(ids) == len(set(ids))


def test_maximum_case_limit():

    engine = CaseGenerator()

    cases = engine.generate_multiple_cases(100)

    assert len(cases) == 100
