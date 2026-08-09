import asyncio

from app.core.governance_orchestration.governance_orchestration_runtime import (
    GovernanceOrchestrationRuntime,
)


def test_governance_orchestration_runtime():
    runtime = GovernanceOrchestrationRuntime()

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

    assert result["status"] == "governance_orchestration_runtime_ready"
    assert runtime_result["score"] >= 90
    assert runtime_result["selected_strategy"] == "light_monitoring"
    assert runtime_result["control_level"] == "light"
    assert runtime_result["risk"] == "low"
    assert runtime_result["confidence"] >= 90
    assert runtime_result["state"] == "governance_strategy_ready"
    assert runtime_result["next_action"] == "light_monitoring"
    assert runtime_result["strategy_ready"] is True
    assert len(runtime_result["strategies_evaluated"]) == 3


if __name__ == "__main__":
    test_governance_orchestration_runtime()
    print("PASS | Governance Orchestration Runtime")
