import asyncio

from app.core.workforce_governance.workforce_governance_runtime import (
    WorkforceGovernanceRuntime,
)


def test_workforce_governance_runtime():
    runtime = WorkforceGovernanceRuntime()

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

    runtime_result = result["runtime"]

    assert result["status"] == "workforce_governance_runtime_ready"
    assert runtime_result["score"] >= 90
    assert runtime_result["evolution_score"] >= 90
    assert runtime_result["confidence"] >= 90
    assert runtime_result["risk"] == "low"
    assert runtime_result["decision"] == "approve"
    assert runtime_result["state"] == "governance_approved"
    assert runtime_result["next_action"] == "authorize_workforce_evolution"
    assert runtime_result["approved"] is True


if __name__ == "__main__":
    test_workforce_governance_runtime()
    print("PASS | Workforce Governance Runtime")
