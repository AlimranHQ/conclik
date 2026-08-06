from app.core.pdf_intelligence.orchestrator.pdf_orchestrator import PDFOrchestrator

engine = PDFOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "enterprise_report.pdf"
)

print(result)

assert result["status"] == "pdf_intelligence_ready"

print("PASS | PDF Intelligence Orchestrator")
