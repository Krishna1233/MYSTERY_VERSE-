

from core.mystery_service import MysteryService


def test_mysteryverse():

    service = MysteryService()

    # 1. Create dynamic case
    case = service.create_case()

    assert case is not None
    assert case.case_id
    assert case.title
    assert case.suspects
    assert case.evidence
    assert case.solution
    assert case.culprit

    # 2. Retrieve case
    saved_case = service.get_case(case.case_id)

    assert saved_case is not None
    assert saved_case.case_id == case.case_id

    # 3. Analyze evidence
    analysis = service.analyze_case_evidence(case.case_id)

    assert analysis is not None
    assert analysis["evidence_count"] > 0

    # 4. Generate story
    story = service.generate_story(case.case_id)

    assert story is not None

    # 5. Start investigation
    started = service.start_investigation(case.case_id)

    assert started is True

    # Duplicate investigation should not start
    duplicate_start = service.start_investigation(
        case.case_id
    )

    assert duplicate_start is False

    # 6. Collect all required evidence
    for evidence in case.evidence:

        collected = service.collect_evidence(
            case.case_id,
            evidence
        )

        assert collected is True

    # 7. Check investigation progress
    progress = service.get_investigation_progress(
        case.case_id
    )

    assert progress is not None
    assert progress["evidence_count"] == len(case.evidence)

    # 8. Verify evidence and culprit
    result = service.verify_solution(
        case.case_id,
        case.evidence,
        accused_suspect=case.culprit
    )

    assert result["success"] is True

    print("MYSTERYVERSE TEST PASSED")


if __name__ == "__main__":
    test_mysteryverse()
