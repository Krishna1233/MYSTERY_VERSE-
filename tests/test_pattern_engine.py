from core.pattern_engine import PatternEngine


def test_pattern_engine():

    engine = PatternEngine()

    result = engine.extract_patterns([
        "Footprints found",
        "Footprints found",
        "Broken window"
    ])

    assert result["total_items"] == 3
    assert result["patterns"]

    similarity = engine.analyze_similarity(
        "fingerprint evidence found",
        "fingerprint evidence collected"
    )

    assert similarity["similarity"] > 0

    summary = engine.get_pattern_summary([
        "Clue A",
        "Clue A",
        "Clue B"
    ])

    assert summary["total_items"] == 3

    print("PATTERN ENGINE TEST PASSED")