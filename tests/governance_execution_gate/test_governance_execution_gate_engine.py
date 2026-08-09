import asyncio

from app.core.governance_execution_gate.governance_execution_gate_engine import (
    GovernanceExecutionGateEngine,
)


def test_governance_execution_gate_engine():

    engine = GovernanceExecutionGateEngine()

    result = asyncio.run(
        engine.evaluate(
            {
                "authorization": {
                    "score": 98.18,
                    "confidence": 98.0,
                    "risk": "low",
                    "strategy": "light_monitoring",
                    "state": "execution_authorized",
                    "execution_authorized": True,
                    "authorization_ready": True,
                }
            }
        )
    )

    print(result)

    gate = result["execution_gate"]

    assert result["status"] == (
        "governance_execution_gate_evaluated"
    )
    assert gate["score"] >= 90
    assert gate["confidence"] >= 90
    assert gate["risk"] == "low"
    assert gate["strategy"] == "light_monitoring"
    assert gate["gate"] == "open"
    assert gate["action"] == "permit_execution"
    assert gate["authorized"] is True
    assert gate["authorization_ready"] is True
    assert gate["execution_permitted"] is True
    assert gate["gate_ready"] is True


if __name__ == "__main__":
    test_governance_execution_gate_engine()
    print("PASS | Governance Execution Gate Engine")
