from app.core.learning_intelligence.monitoring.learning_progress_monitor import LearningProgressMonitor

monitor = LearningProgressMonitor()

monitor.update(
    "EnterpriseKnowledgeLearning",
    "completed"
)

result = monitor.list_progress()

print(result)

assert result["status"] == "learning_progress_available"
assert result["progress"][0]["completed"] is True

print("PASS | Learning Progress Monitor Foundation")
