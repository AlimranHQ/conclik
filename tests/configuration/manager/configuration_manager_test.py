from app.core.configuration.manager.configuration_manager import ConfigurationManager

manager = ConfigurationManager()

manager.set(
    "environment",
    "production"
)

manager.set(
    "service_runtime",
    "enabled"
)

result = manager.list_configurations()

print(result)

assert result["status"] == "configurations_available"
assert result["count"] == 2

print("PASS | Configuration Manager Foundation")
