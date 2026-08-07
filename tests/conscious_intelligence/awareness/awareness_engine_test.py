from app.core.conscious_intelligence.awareness.awareness_engine import AwarenessEngine

engine = AwarenessEngine()

engine.observe(
    "Enterprise Environment",
    "Understand System Context"
)

result = engine.list_awareness()

print(result)

assert result["status"] == "awareness_available"
assert result["awareness"][0]["aware"] is True

print("PASS | Awareness Engine Foundation")
