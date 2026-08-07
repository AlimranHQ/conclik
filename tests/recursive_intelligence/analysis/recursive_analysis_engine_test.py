from app.core.recursive_intelligence.analysis.recursive_analysis_engine import RecursiveAnalysisEngine


engine = RecursiveAnalysisEngine()


engine.analyze(
    "EnterpriseRecursiveIntelligence",
    [
        "Previous Performance",
        "Self Improvement",
        "Optimization Accuracy"
    ]
)


result = engine.list_analyses()

print(result)

assert result["status"] == "recursive_analyses_available"
assert result["analyses"][0]["analyzed"] is True

print("PASS | Recursive Analysis Engine Foundation")
