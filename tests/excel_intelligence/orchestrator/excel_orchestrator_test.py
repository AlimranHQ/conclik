from app.core.excel_intelligence.orchestrator.excel_orchestrator import ExcelOrchestrator

engine = ExcelOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "sales_report.xlsx"
)

print(result)

assert result["status"] == "excel_intelligence_ready"

print("PASS | Excel Intelligence Orchestrator")
