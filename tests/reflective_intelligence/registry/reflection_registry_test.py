from app.core.reflective_intelligence.registry.reflection_registry import ReflectionRegistry

registry = ReflectionRegistry()

registry.register(
    "ExecutionReflection",
    "runtime_reflection"
)

registry.register(
    "DecisionReflection",
    "ai_reflection"
)

result = registry.list_reflections()

print(result)

assert result["status"] == "reflections_available"
assert result["count"] == 2

print("PASS | Reflection Registry Foundation")
