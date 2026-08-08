import asyncio

from app.core.workforce_coordination.workforce_coordination_engine import (
    WorkforceCoordinationEngine,
)


async def run():
    engine = WorkforceCoordinationEngine()

    workforce = {
        "workers": [
            {"name": "worker_alpha", "score": 95.0},
            {"name": "worker_beta", "score": 96.0},
            {"name": "worker_gamma", "score": 94.0},
        ]
    }

    result = await engine.coordinate(workforce)

    print(result)

    coordination = result["coordination"]

    assert result["status"] == "workforce_coordination_completed"
    assert coordination["worker_count"] == 3
    assert coordination["coordination_score"] == 95.0
    assert coordination["mode"] == "coordinated_autonomous_workforce"
    assert coordination["recommendation"] == "coordinate_workforce_execution"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Coordination Engine")
