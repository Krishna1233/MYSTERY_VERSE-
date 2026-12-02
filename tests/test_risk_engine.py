from core.risk_engine import RiskEngine


def test_risk_engine():

    engine = RiskEngine()

    risk = engine.add_risk(
        "CASE-01",
        "Evidence may be destroyed.",
        "High"
    )

    assert risk["level"] == "High"
    assert engine.get_risk_count("CASE-01") == 1

    result = engine.get_risk_score("CASE-01")

    assert result["score"] > 0

    assert engine.update_risk_status(
        "CASE-01",
        risk["risk_id"],
        "Mitigated"
    ) is True

    print("RISK ENGINE TEST PASSED")