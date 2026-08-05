from app.core.executive_ai.confidence.confidence_engine import ConfidenceEngine

engine = ConfidenceEngine()

result = engine.calculate(
    trust_score=100,
    evidence_count=4
)

print(result)

assert result["status"] == "confidence_ready"

print("PASS | Confidence Engine")
