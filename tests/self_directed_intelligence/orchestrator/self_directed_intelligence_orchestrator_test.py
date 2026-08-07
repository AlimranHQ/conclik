from app.core.self_directed_intelligence.orchestrator.self_directed_intelligence_orchestrator import SelfDirectedIntelligenceOrchestrator

engine = SelfDirectedIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "self_directed_intelligence_ready"
assert result["improvement"]["improvement"]["improved"] is True

print("PASS | Self-Directed Intelligence Orchestrator Foundation")
