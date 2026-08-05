from app.core.graphics_intelligence.registration.graphics_capability import GraphicsCapability

capability = GraphicsCapability()

result = capability.register()

print(result)

assert result["status"] == "graphics_capability_ready"
assert "graphics_design" in result["registry"]

print("PASS | Graphics Capability Registration")
