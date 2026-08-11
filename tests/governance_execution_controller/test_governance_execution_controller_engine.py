import asyncio

from app.core.governance_execution_controller.governance_execution_controller_engine import (
    GovernanceExecutionControllerEngine,
)


def test_governance_execution_controller_engine():
    engine = GovernanceExecutionControllerEngine()

    result = asyncio.run(
        engine.evaluate(
            {
                "execution_gate": {
                    "score": 98.59,
                    "confidence": 98.0,
                    "risk": "low",
                    "strategy": "light_monitoring",
                    "gate": "open",
                    "state": "execution_gate_open",
                    "authorized": True,
                    "execution_permitted": True,
                    "gate_ready": True,
                }
            }
        )
    )

    print(result)

    controller = result["execution_controller"]

    assert result["status"] == (
        "governance_execution_controller_evaluated"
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
    test_governance_execution_controller_engine()
    print("PASS | Governance Execution Controller Engine")
