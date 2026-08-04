import asyncio

from app.core.health.integration.runtime_health import runtime_health


print("=== Runtime Health Integration Test ===")


async def main():

    result = runtime_health.check_runtime(
        "Conclik Runtime"
    )

    print(result)

    assert result["status"] == "health_checked"
    assert result["health"]["component"] == "Conclik Runtime"
    assert result["health"]["status"] == "healthy"
    assert result["health"]["details"]["monitor"] == "active"

    print("PASS | Runtime Health Integration working")


asyncio.run(main())
