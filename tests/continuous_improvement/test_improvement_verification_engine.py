import asyncio

from app.core.continuous_improvement.improvement_verification_engine import (
    ImprovementVerificationEngine,
)


async def run():

    engine = ImprovementVerificationEngine()

    result = await engine.verify()

    print(result)

    verification = result["verification"]

    assert result["status"] == "improvement_verification_completed"
    assert verification["before_score"] == 93.78
    assert verification["after_score"] == 96.0
    assert verification["improvement_delta"] == 2.22
    assert verification["status"] == "improvement_verified"
    assert verification["recommendation"] == "retain_improved_strategy"
    assert verification["passed"] is True
    assert verification["after_score"] >= 90
    assert verification["improvement_delta"] > 0

    print("PASS | Improvement Verification Engine")


if __name__ == "__main__":
    asyncio.run(run())
