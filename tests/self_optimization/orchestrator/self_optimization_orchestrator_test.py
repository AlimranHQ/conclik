from app.core.self_optimization.orchestrator.self_optimization_orchestrator import SelfOptimizationOrchestrator

engine = SelfOptimizationOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "self_optimization_ready"
assert result["state"]["state"]["successful"] is True

print("PASS | Self Optimization Orchestrator Foundation")
