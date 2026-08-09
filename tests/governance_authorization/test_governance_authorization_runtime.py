import asyncio

from app.core.governance_authorization.governance_authorization_runtime import (
    GovernanceAuthorizationRuntime,
)


def test_governance_authorization_runtime():

    context = {
        "learning": {"score": 96},
        "performance": {"score": 95},
        "coordination": {"score": 94},
        "autonomy": {"score": 97},
        "optimization": {"score": 96},
    }

    runtime = GovernanceAuthorizationRuntime()

    result = asyncio.run(
        runtime.run(context)
    )

    print(result)

    runtime_result = result["runtime"]

    assert result["status"] == (
        "governance_authorization_runtime_ready"
    )

    assert runtime_result["score"] >= 90
    assert runtime_result["confidence"] >= 90
    assert runtime_result["risk"] == "low"
    assert runtime_result["strategy"] == "light_monitoring"

    assert runtime_result["authorization"] == "authorize"
    assert runtime_result["action"] == "authorize_execution"

    assert runtime_result["state"] == "execution_authorized"
    assert runtime_result["next_action"] == "authorize_execution"

    assert runtime_result["approved"] is True
    assert runtime_result["execution_authorized"] is True
    assert runtime_result["authorization_ready"] is True


if __name__ == "__main__":
    test_governance_authorization_runtime()
    print("PASS | Governance Authorization Runtime")
