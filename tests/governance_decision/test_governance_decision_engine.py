import asyncio

from app.core.governance_decision.governance_decision_engine import (
    GovernanceDecisionEngine,
)


def test_governance_decision_engine():
    engine = GovernanceDecisionEngine()

    result = asyncio.run(
        engine.decide(
            {
                "runtime": {
                    "score": 96.11,
                    "confidence": 98.0,
                    "risk": "low",
                    "selected_strategy": "light_monitoring",
                    "strategy_ready": True,
                }
            }
        )
    )

    print(result)

    decision = result["decision"]

    assert result["status"] == "governance_decision_evaluated"
    assert decision["score"] >= 90
    assert decision["confidence"] >= 90
    assert decision["risk"] == "low"
    assert decision["strategy"] == "light_monitoring"
    assert decision["decision"] == "approve"
    assert decision["action"] == "authorize_governance_strategy"
    assert decision["strategy_ready"] is True
    assert decision["approved"] is True
    assert decision["decision_ready"] is True


if __name__ == "__main__":
    test_governance_decision_engine()
    print("PASS | Governance Decision Engine")
