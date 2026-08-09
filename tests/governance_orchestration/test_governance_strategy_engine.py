import asyncio

from app.core.governance_orchestration.governance_strategy_engine import (
    GovernanceStrategyEngine,
)


def test_governance_strategy_engine():
    engine = GovernanceStrategyEngine()

    result = asyncio.run(
        engine.evaluate(
            {
                "adaptive_governance": {
                    "score": 97.28,
                    "confidence": 98.0,
                    "risk": "low",
                    "control_level": "light",
                    "execution_ready": True,
                }
            }
        )
    )

    print(result)

    strategy = result["strategy"]

    assert result["status"] == "governance_strategy_evaluated"
    assert strategy["score"] >= 90
    assert strategy["selected"] == "light_monitoring"
    assert strategy["control_level"] == "light"
    assert strategy["risk"] == "low"
    assert strategy["confidence"] >= 90
    assert strategy["execution_ready"] is True
    assert strategy["strategy_ready"] is True
    assert len(strategy["strategies_evaluated"]) == 3


if __name__ == "__main__":
    test_governance_strategy_engine()
    print("PASS | Governance Strategy Engine")
