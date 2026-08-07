from app.core.conscious_intelligence.orchestrator.conscious_intelligence_orchestrator import ConsciousIntelligenceOrchestrator

engine = ConsciousIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "conscious_intelligence_ready"
assert result["state"]["state"]["aware"] is True

print("PASS | Conscious Intelligence Orchestrator Foundation")
