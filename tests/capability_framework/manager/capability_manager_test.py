from app.core.capability_framework.manager.capability_manager import CapabilityManager

manager = CapabilityManager()

manager.enable("graphics_design")

result = manager.health()

print(result)

assert result["status"] == "capability_manager_ready"
assert "graphics_design" in result["registry"]["capabilities"]

print("PASS | Capability Manager")
