import asyncio

from app.core.workforce_governance.workforce_governance_engine import (
    WorkforceGovernanceEngine,
)


def test_workforce_governance_engine():
    engine = WorkforceGovernanceEngine()

    result = asyncio.run(
        engine.evaluate(
            {
                "orchestration": {
                    "score": 95.6,
                    "decision": "evolve",
                    "evolution_ready": True,
                }
            }
        )
    )

    print(result)

    governance = result["governance"]

    assert result["status"] == "governance_evaluated"
    assert governance["score"] >= 90
    assert governance["confidence"] >= 90
    assert governance["risk"] == "low"
    assert governance["decision"] == "approve"
    assert governance["approved"] is True


if __name__ == "__main__":
    test_workforce_governance_engine()
    print("PASS | Workforce Governance Engine")
