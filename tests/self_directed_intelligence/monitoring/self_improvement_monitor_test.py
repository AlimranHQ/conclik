from app.core.self_directed_intelligence.monitoring.self_improvement_monitor import SelfImprovementMonitor

monitor = SelfImprovementMonitor()

monitor.update(
    "EnterpriseSelfDirectedIntelligence",
    "optimized"
)

result = monitor.list_improvements()

print(result)

assert result["status"] == "self_improvements_available"
assert result["improvements"][0]["improved"] is True

print("PASS | Self Improvement Monitor Foundation")
