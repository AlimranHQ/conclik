from app.core.adaptive_intelligence.monitoring.adaptation_state_monitor import AdaptationStateMonitor

monitor = AdaptationStateMonitor()

monitor.update(
    "LearningOptimizationStrategy",
    "optimized"
)

result = monitor.list_states()

print(result)

assert result["status"] == "adaptation_states_available"
assert result["states"][0]["successful"] is True

print("PASS | Adaptation State Monitor Foundation")
