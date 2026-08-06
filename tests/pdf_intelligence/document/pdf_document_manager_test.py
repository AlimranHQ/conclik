from app.core.pdf_intelligence.document.pdf_document_manager import PDFDocumentManager

manager = PDFDocumentManager()

manager.open("enterprise_report.pdf")
manager.set_pages("enterprise_report.pdf", 25)

result = manager.info("enterprise_report.pdf")

print(result)

assert result["status"] == "pdf_document_ready"
assert result["document"]["pages"] == 25

print("PASS | PDF Document Manager")
