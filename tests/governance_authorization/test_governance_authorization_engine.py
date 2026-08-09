import asyncio

from app.core.governance_authorization.governance_authorization_engine import (
    GovernanceAuthorizationEngine,
)


def test_governance_authorization_engine():
    engine = GovernanceAuthorizationEngine()

    result = asyncio.run(
        engine.authorize(
            {
                "decision": {
                    "score": 97.36,
                    "confidence": 98.0,
                    "risk": "low",
                    "strategy": "light_monitoring",
                    "state": "governance_authorized",
                    "approved": True,
                    "decision_ready": True,
                }
            }
        )
    )

    print(result)

    authorization = result["authorization"]

    assert result["status"] == "governance_authorization_evaluated"
    assert authorization["score"] >= 90
    assert authorization["confidence"] >= 90
    assert authorization["risk"] == "low"
    assert authorization["strategy"] == "light_monitoring"
    assert authorization["authorization"] == "authorize"
    assert authorization["action"] == "authorize_execution"
    assert authorization["approved"] is True
    assert authorization["decision_ready"] is True
    assert authorization["execution_authorized"] is True
    assert authorization["authorization_ready"] is True


if __name__ == "__main__":
    test_governance_authorization_engine()
    print("PASS | Governance Authorization Engine")
