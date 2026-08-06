from app.core.pdf_intelligence.text.pdf_text_extractor import PDFTextExtractor

extractor = PDFTextExtractor()

result = extractor.extract("enterprise_report.pdf")

print(result)

assert result["status"] == "text_extracted"
assert result["words"] == 5

print("PASS | PDF Text Extractor")
