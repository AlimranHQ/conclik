from app.core.adaptive_replanning.adaptive_replanning_engine import AdaptiveReplanningEngine

engine = AdaptiveReplanningEngine()

engine.replan(
    "EnterpriseAGIDecision",
    45
)

result = engine.list_replans()

print(result)

assert result["status"] == "adaptive_replans_available"
assert result["replans"][0]["replanned"] is True
assert result["replans"][0]["strategy"] == "generate_new_strategy"

print("PASS | Adaptive Replanning Engine Foundation")
