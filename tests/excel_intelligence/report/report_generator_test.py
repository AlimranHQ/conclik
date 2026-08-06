from app.core.excel_intelligence.report.report_generator import ReportGenerator

generator = ReportGenerator()

result = generator.generate(
    "sales_report.xlsx",
    "Monthly sales increased by 18%"
)

print(result)

assert result["status"] == "report_generated"
assert result["format"] == "enterprise_ai_report"
assert result["workbook"] == "sales_report.xlsx"

print("PASS | AI Report Generator Foundation")
