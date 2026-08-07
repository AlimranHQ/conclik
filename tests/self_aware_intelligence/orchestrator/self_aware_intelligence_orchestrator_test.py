from app.core.self_aware_intelligence.orchestrator.self_aware_intelligence_orchestrator import SelfAwareIntelligenceOrchestrator

engine = SelfAwareIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "self_aware_intelligence_ready"
assert result["state"]["state"]["self_aware"] is True

print("PASS | Self-Aware Intelligence Orchestrator Foundation")
