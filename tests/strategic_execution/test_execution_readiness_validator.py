import asyncio

from app.core.strategic_execution.execution_readiness_validator import (
    ExecutionReadinessValidator,
)


async def run():

    validator = ExecutionReadinessValidator()

    result = await validator.validate(
        {
            "readiness_score": 95.01,
            "readiness": "high",
        },
        {
            "resource_utilization": 90.0,
        },
    )

    print(result)

    assert result["status"] == (
        "execution_readiness_validated"
    )

    validation = result["validation"]

    assert validation["score"] == 93.01

    assert validation["status"] == (
        "execution_ready"
    )

    assert validation["recommendation"] == (
        "authorize_strategic_execution"
    )

    assert validation["readiness_score"] == 95.01
    assert validation["resource_utilization"] == 90.0

    print(
        "PASS | Execution Readiness Validator"
    )


asyncio.run(run())
