import asyncio

from app.core.autonomous_workforce.workforce_scaling_decision_engine import (
    WorkforceScalingDecisionEngine,
)


async def run():
    engine = WorkforceScalingDecisionEngine()

    result = await engine.decide()

    print(result)

    decision = result["decision"]

    assert result["status"] == "workforce_scaling_decision_ready"
    assert decision["score"] >= 90
    assert decision["status"] == "scaling_authorized"
    assert decision["action"] == "authorize_autonomous_workforce_scaling"
    assert decision["priority"] == "critical"
    assert decision["target_workers"] == 500

    print("PASS | Workforce Scaling Decision Engine")


if __name__ == "__main__":
    asyncio.run(run())
