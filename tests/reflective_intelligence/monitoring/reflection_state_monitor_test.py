from app.core.reflective_intelligence.monitoring.reflection_state_monitor import ReflectionStateMonitor

monitor = ReflectionStateMonitor()

monitor.update(
    "ExecutionReflection",
    "completed"
)

result = monitor.list_states()

print(result)

assert result["status"] == "reflection_states_available"
assert result["states"][0]["improved"] is True

print("PASS | Reflection State Monitor Foundation")
