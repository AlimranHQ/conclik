from app.core.search_intelligence.orchestrator.search_orchestrator import SearchOrchestrator

orchestrator = SearchOrchestrator()

result = orchestrator.run(
    "Enterprise AI"
)

print(result)

assert result["status"] == "search_intelligence_ready"
assert result["security"]["authorized"] is True

print("PASS | Search Intelligence Orchestrator")
