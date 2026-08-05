from app.core.executive_ai.brief.executive_brief_builder import ExecutiveBriefBuilder

builder = ExecutiveBriefBuilder()

result = builder.build(
    "Why should we choose Conclik?"
)

print(result)

assert result["status"] == "brief_ready"
assert len(result["sections"]) == 8

print("PASS | Executive Brief Builder")
