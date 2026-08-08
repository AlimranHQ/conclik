import asyncio

from app.core.autonomous_workforce.autonomous_workforce_engine import (
    AutonomousWorkforceEngine,
)


async def run():
    engine = AutonomousWorkforceEngine()

    result = await engine.assess()

    print(result)

    workforce = result["workforce"]

    assert result["status"] == "autonomous_workforce_assessed"
    assert workforce["readiness_score"] >= 90
    assert workforce["readiness"] in {
        "enterprise_ready",
        "high",
        "insufficient",
    }
    assert workforce["recommendation"] in {
        "activate_autonomous_workforce",
        "prepare_autonomous_workforce",
        "strengthen_workforce_foundation",
    }

    print("PASS | Autonomous Workforce Engine")


if __name__ == "__main__":
    asyncio.run(run())
