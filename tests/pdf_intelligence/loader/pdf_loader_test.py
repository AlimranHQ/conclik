from app.core.pdf_intelligence.loader.pdf_loader import PDFLoader

loader = PDFLoader()

loader.load("enterprise_report.pdf")

result = loader.list()

print(result)

assert result["status"] == "pdf_loader_ready"
assert "enterprise_report.pdf" in result["files"]

print("PASS | PDF Loader Foundation")
