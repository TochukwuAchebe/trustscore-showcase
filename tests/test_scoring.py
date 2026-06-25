from examples.scoring import Application, score_application


def test_consent_required():
    result = score_application(Application(False, 90, 80, 0.2, 90, 100))
    assert result["decision"] == "decline"
    assert "CONSENT_REQUIRED" in result["reasonCodes"]


def test_strong_application_approved():
    result = score_application(Application(True, 85, 80, 0.2, 90, 100))
    assert result["decision"] == "approve"


def test_high_obligation_flagged():
    result = score_application(Application(True, 55, 55, 0.7, 60, 90))
    assert "HIGH_OBLIGATION_RATIO" in result["reasonCodes"]
