from app.core.meta_intelligence.orchestrator.meta_intelligence_orchestrator import MetaIntelligenceOrchestrator

engine = MetaIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "meta_intelligence_ready"
assert result["state"]["state"]["healthy"] is True

print("PASS | Meta Intelligence Orchestrator Foundation")
