
from core.mystery_service import MysteryService


def test_mysteryverse():

    service = MysteryService()

    # Create dynamic case
    case = service.create_case()

    assert case is not None
    assert case.case_id
    assert case.title
    assert case.suspects
    assert case.evidence
    assert case.solution

    # Retrieve case
    saved_case = service.get_case(case.case_id)
    assert saved_case is not None

    # Analyze evidence
    analysis = service.analyze_case_evidence(case.case_id)
    assert analysis["evidence_count"] > 0

    # Generate story
    story = service.generate_story(case.case_id)
    assert story is not None

    # Start investigation
    started = service.start_investigation(case.case_id)
    assert started is True

    # Collect evidence
    for evidence in case.evidence:
        service.collect_evidence(case.case_id, evidence)

    # Verify solution
    result = service.verify_solution(
        case.case_id,
        case.evidence
    )

    assert result["success"] is True

    print("MYSTERYVERSE TEST PASSED")


if __name__ == "__main__":
    test_mysteryverse()
