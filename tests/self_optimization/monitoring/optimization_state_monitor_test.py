from app.core.self_optimization.monitoring.optimization_state_monitor import OptimizationStateMonitor

monitor = OptimizationStateMonitor()

monitor.update(
    "PerformanceOptimization",
    "optimized"
)

result = monitor.list_states()

print(result)

assert result["status"] == "optimization_states_available"
assert result["states"][0]["successful"] is True

print("PASS | Optimization State Monitor Foundation")
