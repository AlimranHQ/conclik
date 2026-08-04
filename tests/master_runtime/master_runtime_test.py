import asyncio

from app.core.master_runtime.master_runtime import master_runtime


print("=== Master Runtime Test ===")


async def main():

    result = await master_runtime.run(
        "Build Conclik AI Operating System"
    )

    print(result)

    assert result["result"]["status"] == "completed"
    assert result["result"]["runtime"] == "master_runtime"

    assert result["contract"]["valid"] is True
    assert result["contract"]["status"] == "contract_pass"

    assert (
        result["result"]["health"]["status"]
        == "health_checked"
    )

    print("PASS | Master Runtime working")


asyncio.run(main())
