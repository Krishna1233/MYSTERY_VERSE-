from core.solution_engine import SolutionEngine


def test_solution_engine():

    engine = SolutionEngine()

    assert engine.register_solution(
        "CASE-01",
        "Curator stole the artifact.",
        ["Fingerprint", "Key"],
        "Curator"
    )

    result = engine.verify_investigation(
        "CASE-01",
        ["Fingerprint", "Key"],
        "Curator"
    )

    assert result["success"] is True

    assert engine.solution_exists("CASE-01")
    assert engine.get_solution_count() == 1

    print("SOLUTION ENGINE TEST PASSED")