import asyncio

from app.core.master_runtime.controller.execution_controller import (
    execution_controller,
)


print("=== Execution Controller Test ===")


async def main():

    result = await execution_controller.execute(
        "Build Conclik AI Operating System"
    )

    print(result)

    assert result["status"] == "execution_completed"
    assert result["goal"] == "Build Conclik AI Operating System"

    assert result["pipeline"]["status"] == "pipeline_connected"

    print("PASS | Execution Controller working")


asyncio.run(main())
