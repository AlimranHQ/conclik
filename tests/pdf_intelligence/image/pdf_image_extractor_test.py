from app.core.pdf_intelligence.image.pdf_image_extractor import PDFImageExtractor

extractor = PDFImageExtractor()

result = extractor.extract("enterprise_report.pdf")

print(result)

assert result["status"] == "pdf_images_extracted"
assert result["total_images"] == 1
assert result["images"][0]["name"] == "page1_image1.png"

print("PASS | PDF Image Extractor")
