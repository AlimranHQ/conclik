import asyncio

from app.core.risk_adaptive_governance.risk_adaptive_governance_runtime import (
    RiskAdaptiveGovernanceRuntime,
)


def test_risk_adaptive_governance_runtime():
    runtime = RiskAdaptiveGovernanceRuntime()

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

    assert result["status"] == "risk_adaptive_governance_runtime_ready"
    assert runtime_result["score"] >= 90
    assert runtime_result["governance_score"] >= 90
    assert runtime_result["confidence"] >= 90
    assert runtime_result["risk"] == "low"
    assert runtime_result["control_level"] == "light"
    assert runtime_result["adaptive_action"] == "proceed_with_monitoring"
    assert runtime_result["state"] == "adaptive_execution_ready"
    assert runtime_result["next_action"] == "proceed_with_monitoring"
    assert runtime_result["execution_ready"] is True


if __name__ == "__main__":
    test_risk_adaptive_governance_runtime()
    print("PASS | Risk-Adaptive Governance Runtime")
