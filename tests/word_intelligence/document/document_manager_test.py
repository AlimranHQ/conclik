from app.core.word_intelligence.document.document_manager import DocumentManager

manager = DocumentManager()

manager.open("business_report.docx")
manager.add_paragraph(
    "business_report.docx",
    "Executive Summary"
)

result = manager.info("business_report.docx")

print(result)

assert result["status"] == "document_ready"
assert "Executive Summary" in result["document"]["paragraphs"]

print("PASS | Document Manager")
