from app.core.observability.orchestrator.observability_orchestrator import ObservabilityOrchestrator

observability = ObservabilityOrchestrator()

result = observability.collect()

print(result)

assert result["status"] == "observability_ready"
assert result["logging"]["status"] == "log_created"
assert result["metrics"]["status"] == "metric_recorded"
assert result["audit"]["status"] == "audit_record_created"

print("PASS | Observability Orchestrator Foundation")
