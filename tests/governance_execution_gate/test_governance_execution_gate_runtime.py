import asyncio

from app.core.governance_execution_gate.governance_execution_gate_runtime import (
    GovernanceExecutionGateRuntime,
)


async def test_governance_execution_gate_runtime():
    context = {
        "learning": {"score": 96},
        "performance": {"score": 95},
        "coordination": {"score": 94},
        "autonomy": {"score": 97},
        "optimization": {"score": 96},
    }

    runtime = GovernanceExecutionGateRuntime()
    result = await runtime.run(context)

    print(result)

    runtime_result = result["runtime"]

    assert runtime_result["score"] >= 90
    assert runtime_result["confidence"] >= 90
    assert runtime_result["risk"] == "low"
    assert runtime_result["strategy"] == "light_monitoring"
    assert runtime_result["gate"] == "open"
    assert runtime_result["action"] == "permit_execution"
    assert runtime_result["state"] == "execution_gate_open"
    assert runtime_result["next_action"] == "permit_execution"
    assert runtime_result["authorized"] is True
    assert runtime_result["authorization_ready"] is True
    assert runtime_result["execution_permitted"] is True
    assert runtime_result["gate_ready"] is True

    print("Gate Score:", runtime_result["score"])
    print("Gate:", runtime_result["gate"])
    print("Action:", runtime_result["action"])
    print("Confidence:", runtime_result["confidence"])
    print("PASS MARK: 90+")
    print("PASS | Governance Execution Gate Runtime")


if __name__ == "__main__":
    asyncio.run(test_governance_execution_gate_runtime())
