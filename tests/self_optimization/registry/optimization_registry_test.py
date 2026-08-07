from app.core.self_optimization.registry.optimization_registry import OptimizationRegistry

registry = OptimizationRegistry()

registry.register(
    "PerformanceOptimization",
    "system_optimization"
)

registry.register(
    "ResourceOptimization",
    "runtime_optimization"
)

result = registry.list_optimizations()

print(result)

assert result["status"] == "optimizations_available"
assert result["count"] == 2

print("PASS | Optimization Registry Foundation")
