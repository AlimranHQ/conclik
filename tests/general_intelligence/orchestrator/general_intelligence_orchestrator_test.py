from app.core.general_intelligence.orchestrator.general_intelligence_orchestrator import GeneralIntelligenceOrchestrator

engine = GeneralIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "general_intelligence_ready"
assert result["state"]["state"]["healthy"] is True

print("PASS | General Intelligence Orchestrator Foundation")
