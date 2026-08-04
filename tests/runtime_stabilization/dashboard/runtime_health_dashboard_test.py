import asyncio

from app.core.runtime_stabilization.dashboard.runtime_health_dashboard import (
    runtime_health_dashboard,
)


print("=== Runtime Health Dashboard Test ===")


async def main():

    result = await runtime_health_dashboard.status()

    print(result)

    assert result["status"] == "dashboard_ready"
    assert result["runtime"] == "healthy"

    assert result["services"]["logger"] == "online"
    assert result["services"]["error_handler"] == "online"
    assert result["services"]["benchmark"] == "online"
    assert result["services"]["config_manager"] == "online"

    print("PASS | Runtime Health Dashboard")


asyncio.run(main())
