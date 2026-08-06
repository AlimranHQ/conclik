from app.core.word_intelligence.orchestrator.word_orchestrator import WordOrchestrator

engine = WordOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "business_report.docx"
)

print(result)

assert result["status"] == "word_intelligence_ready"

print("PASS | Word Intelligence Orchestrator")
