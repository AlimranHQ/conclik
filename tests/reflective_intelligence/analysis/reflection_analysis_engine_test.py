from app.core.reflective_intelligence.analysis.reflection_analysis_engine import ReflectionAnalysisEngine

engine = ReflectionAnalysisEngine()

engine.analyze(
    "ExecutionReflection",
    [
        "Accuracy",
        "Performance",
        "Improvement"
    ]
)

result = engine.list_analyses()

print(result)

assert result["status"] == "reflection_analyses_available"
assert result["analyses"][0]["analyzed"] is True

print("PASS | Reflection Analysis Engine Foundation")
