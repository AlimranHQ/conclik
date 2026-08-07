from app.core.cognitive_intelligence.reasoning.reasoning_engine import ReasoningEngine

engine = ReasoningEngine()

engine.reason(
    "Enterprise AI Context",
    "Improve Decision Quality"
)

result = engine.list_reasonings()

print(result)

assert result["status"] == "reasonings_available"
assert result["reasonings"][0]["reasoned"] is True

print("PASS | Reasoning Engine Foundation")
