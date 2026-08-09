import asyncio

from app.core.risk_adaptive_governance.risk_adaptive_governance_engine import (
    RiskAdaptiveGovernanceEngine,
)


def test_risk_adaptive_governance_engine():
    engine = RiskAdaptiveGovernanceEngine()

    result = asyncio.run(
        engine.evaluate(
            {
                "governance": {
                    "score": 96.8,
                    "confidence": 98.0,
                    "risk": "low",
                    "approved": True,
                }
            }
        )
    )

    print(result)

    adaptive = result["adaptive_governance"]

    assert result["status"] == "risk_adaptive_governance_evaluated"
    assert adaptive["score"] >= 90
    assert adaptive["governance_score"] >= 90
    assert adaptive["confidence"] >= 90
    assert adaptive["risk"] == "low"
    assert adaptive["control_level"] == "light"
    assert adaptive["adaptive_action"] == "proceed_with_monitoring"
    assert adaptive["approved"] is True
    assert adaptive["execution_ready"] is True


if __name__ == "__main__":
    test_risk_adaptive_governance_engine()
    print("PASS | Risk-Adaptive Governance Engine")
