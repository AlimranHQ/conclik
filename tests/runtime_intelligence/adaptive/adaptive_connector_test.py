import asyncio

from app.core.runtime_intelligence.adaptive.adaptive_connector import (
    adaptive_connector,
)


print("=== Adaptive Optimization Connector Test ===")


async def main():

    result = await adaptive_connector.run(
        {
            "decision": "continue",
        }
    )

    print(result)

    assert result["status"] == "adaptive_connected"
    assert result["decision"] == "continue"

    assert (
        result["adaptive"]["status"]
        == "adaptive_ready"
    )

    assert (
        result["adaptive"]["strategy"]
        == "keep_strategy"
    )

    print("PASS | Adaptive Optimization Connector working")


asyncio.run(main())
