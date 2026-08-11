import asyncio

from app.core.execution_monitoring.execution_deviation_detector import (
    ExecutionDeviationDetector,
)


async def test_execution_deviation_detector():
    context = {
        "expected": {"score": 95},
        "performance": {"score": 93},
    }

    detector = ExecutionDeviationDetector()
    result = await detector.detect(context)

    print(result)

    deviation = result["deviation"]

    assert result["status"] == (
        "execution_deviation_detected"
    )
    assert deviation["expected_score"] == 95
    assert deviation["actual_score"] == 93
    assert deviation["deviation"] == 2
    assert deviation["severity"] == "low"
    assert deviation["recommendation"] == "continue_execution"
    assert deviation["execution_state"] == "execution_started"


if __name__ == "__main__":
    asyncio.run(test_execution_deviation_detector())
    print("PASS | Execution Deviation Detector")
