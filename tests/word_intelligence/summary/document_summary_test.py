from app.core.word_intelligence.summary.document_summary import DocumentSummary

engine = DocumentSummary()

result = engine.generate(
    "Business Report",
    12
)

print(result)

assert result["status"] == "summary_generated"
assert result["ai"] is True
assert result["paragraphs"] == 12

print("PASS | AI Document Summary")
