from app.core.knowledge_intelligence.summary.knowledge_summary import KnowledgeSummary

summary = KnowledgeSummary()

result = summary.summarize(
    "Enterprise Knowledge Base",
    120,
    350
)

print(result)

assert result["status"] == "knowledge_summary_generated"
assert result["ai"] is True

print("PASS | AI Knowledge Summary")
