from app.core.pdf_intelligence.table.pdf_table_extractor import PDFTableExtractor

extractor = PDFTableExtractor()

result = extractor.extract(
    "RevenueTable",
    20,
    8
)

print(result)

assert result["status"] == "pdf_table_extracted"
assert result["rows"] == 20
assert result["columns"] == 8
assert result["cells"] == 160

print("PASS | PDF Table Extractor")
