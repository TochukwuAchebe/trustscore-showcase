from dataclasses import dataclass


@dataclass
class Application:
    consent_given: bool
    repayment_score: int
    income_stability: int
    obligation_ratio: float
    account_consistency: int
    application_completeness: int


def score_application(app: Application) -> dict:
    if not app.consent_given:
        return {
            "score": None,
            "decision": "decline",
            "reasonCodes": ["CONSENT_REQUIRED"],
        }

    obligation_score = max(0, 100 - int(app.obligation_ratio * 100))
    score = round(
        app.repayment_score * 0.35
        + app.income_stability * 0.2
        + obligation_score * 0.2
        + app.account_consistency * 0.15
        + app.application_completeness * 0.1
    )

    if score >= 75:
        decision = "approve"
    elif score >= 65:
        decision = "manual_review"
    elif score >= 55:
        decision = "conditional_offer"
    else:
        decision = "decline"

    reasons = []
    if app.repayment_score < 60:
        reasons.append("LOW_REPAYMENT_HISTORY")
    if app.obligation_ratio > 0.5:
        reasons.append("HIGH_OBLIGATION_RATIO")
    if app.income_stability < 60:
        reasons.append("LOW_INCOME_STABILITY")
    if not reasons:
        reasons.append("POSITIVE_RISK_PROFILE")

    return {"score": score, "decision": decision, "reasonCodes": reasons}
