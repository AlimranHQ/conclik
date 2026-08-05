from app.core.graphics_intelligence.runtime.graphics_runtime import GraphicsRuntime

runtime = GraphicsRuntime()

result = runtime.execute("create_logo")

print(result)

assert result["status"] == "graphics_runtime_ready"
assert result["skill"] == "graphics_design"
assert result["execution"] == "completed"

print("PASS | Graphics Runtime")
