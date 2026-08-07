from app.core.self_optimization.analysis.performance_analysis_engine import PerformanceAnalysisEngine

engine = PerformanceAnalysisEngine()

engine.analyze(
    "EnterpriseRuntime",
    [
        "Latency",
        "Throughput",
        "ResourceUsage"
    ]
)

result = engine.list_analyses()

print(result)

assert result["status"] == "performance_analyses_available"
assert result["analyses"][0]["analyzed"] is True

print("PASS | Performance Analysis Engine Foundation")
