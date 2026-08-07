from app.core.learning_intelligence.registry.learning_registry import LearningRegistry
from app.core.learning_intelligence.analysis.learning_analysis_engine import LearningAnalysisEngine
from app.core.learning_intelligence.monitoring.learning_progress_monitor import LearningProgressMonitor


class LearningIntelligenceOrchestrator:

    def __init__(self):

        self.registry = LearningRegistry()
        self.analysis = LearningAnalysisEngine()
        self.monitor = LearningProgressMonitor()


    def run(self):

        registered = self.registry.register(
            "EnterpriseKnowledgeLearning",
            "ai_learning"
        )

        analysis = self.analysis.analyze(
            "EnterpriseKnowledgeLearning",
            [
                "Accuracy",
                "Retention",
                "Improvement"
            ]
        )

        progress = self.monitor.update(
            "EnterpriseKnowledgeLearning",
            "completed"
        )

        return {
            "status": "learning_intelligence_ready",
            "registry": registered,
            "analysis": analysis,
            "progress": progress
        }
