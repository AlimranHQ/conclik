from app.core.pdf_intelligence.summary.pdf_summary import PDFSummary

engine = PDFSummary()

result = engine.generate(
    "enterprise_report.pdf",
    25
)

print(result)

assert result["status"] == "pdf_summary_generated"
assert result["ai"] is True
assert result["pages"] == 25

print("PASS | AI PDF Summary")
