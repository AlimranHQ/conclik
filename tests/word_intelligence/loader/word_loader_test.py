from app.core.word_intelligence.loader.word_loader import WordLoader

loader = WordLoader()

loader.load("business_report.docx")

result = loader.list()

print(result)

assert result["status"] == "word_loader_ready"
assert "business_report.docx" in result["documents"]

print("PASS | Word Loader Foundation")
