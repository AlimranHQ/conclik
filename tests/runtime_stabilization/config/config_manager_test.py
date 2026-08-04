import asyncio

from app.core.runtime_stabilization.config.config_manager import (
    config_manager,
)


print("=== Configuration Manager Test ===")


async def main():

    # Default configuration
    config = await config_manager.all()

    print(config)

    assert config["status"] == "config_ready"
    assert config["config"]["runtime_mode"] == "production"
    assert config["config"]["auto_recovery"] is True

    # Update configuration
    result = await config_manager.set(
        "debug",
        True,
    )

    print(result)

    assert result["status"] == "updated"

    debug = await config_manager.get("debug")

    assert debug is True

    print("PASS | Configuration Manager")


asyncio.run(main())
