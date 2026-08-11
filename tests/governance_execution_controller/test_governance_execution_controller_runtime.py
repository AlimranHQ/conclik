import asyncio

from app.core.governance_execution_controller.governance_execution_controller_runtime import (
    GovernanceExecutionControllerRuntime,
)


async def test_governance_execution_controller_runtime():
    context = {
        "learning": {"score": 96},
        "performance": {"score": 95},
        "coordination": {"score": 94},
        "autonomy": {"score": 97},
        "optimization": {"score": 96},
    }

    runtime = GovernanceExecutionControllerRuntime()
    result = await runtime.run(context)

    print(result)

    controller = result["runtime"]

    assert result["status"] == (
        "governance_execution_controller_runtime_ready"
    )
    assert controller["score"] >= 90
    assert controller["confidence"] >= 90
    assert controller["risk"] == "low"
    assert controller["strategy"] == "light_monitoring"
    assert controller["controller"] == "execute"
    assert controller["action"] == "start_execution"
    assert controller["state"] == "execution_started"
    assert controller["next_action"] == "monitor_execution"
    assert controller["authorized"] is True
    assert controller["execution_permitted"] is True
    assert controller["execution_started"] is True
    assert controller["controller_ready"] is True


if __name__ == "__main__":
    asyncio.run(test_governance_execution_controller_runtime())
    print("PASS | Governance Execution Controller Runtime")
