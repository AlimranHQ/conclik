from app.core.executive_ai.generator.executive_brief_generator import ExecutiveBriefGenerator


generator = ExecutiveBriefGenerator()

result = generator.generate(
    "Why should enterprises choose Conclik?"
)

print(result)

assert result["status"] == "executive_brief_ready"

assert result["confidence"] == 100

assert "Security & Compliance" in result["sections"]

print("PASS | Executive Brief Generator")
