import asyncio

from app.core.governance_decision.governance_decision_runtime import (
    GovernanceDecisionRuntime,
)


def test_governance_decision_runtime():
    runtime = GovernanceDecisionRuntime()

    result = asyncio.run(
        runtime.run(
            {
                "learning": {"score": 96},
                "performance": {"score": 95},
                "coordination": {"score": 94},
                "autonomy": {"score": 97},
                "optimization": {"score": 96},
            }
        )
    )

    print(result)

    decision = result["runtime"]

    assert result["status"] == "governance_decision_runtime_ready"
    assert decision["score"] >= 90
    assert decision["confidence"] >= 90
    assert decision["risk"] == "low"
    assert decision["strategy"] == "light_monitoring"
    assert decision["decision"] == "approve"
    assert decision["action"] == "authorize_governance_strategy"
    assert decision["state"] == "governance_authorized"
    assert decision["next_action"] == "authorize_governance_strategy"
    assert decision["approved"] is True
    assert decision["decision_ready"] is True


if __name__ == "__main__":
    test_governance_decision_runtime()
    print("PASS | Governance Decision Runtime")
