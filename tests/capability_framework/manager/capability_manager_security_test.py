from app.core.capability_framework.manager.capability_manager import CapabilityManager


manager = CapabilityManager()

result = manager.enable(
    "graphics_design"
)

print(result)

assert result["status"] == "capability_enabled"
assert result["security"]["authorized"] is True

print("PASS | Capability Manager Security Integration")
