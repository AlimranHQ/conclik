from app.core.learning_intelligence.analysis.learning_analysis_engine import LearningAnalysisEngine

engine = LearningAnalysisEngine()

engine.analyze(
    "EnterpriseKnowledgeLearning",
    [
        "Accuracy",
        "Retention",
        "Improvement"
    ]
)

result = engine.list_analyses()

print(result)

assert result["status"] == "learning_analyses_available"
assert result["analyses"][0]["analyzed"] is True

print("PASS | Learning Analysis Engine Foundation")
