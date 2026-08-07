from app.core.cognitive_intelligence.orchestrator.cognitive_intelligence_orchestrator import CognitiveIntelligenceOrchestrator

engine = CognitiveIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "cognitive_intelligence_ready"
assert result["state"]["state"]["healthy"] is True

print("PASS | Cognitive Intelligence Orchestrator Foundation")
