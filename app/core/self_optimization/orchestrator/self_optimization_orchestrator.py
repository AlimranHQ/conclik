from app.core.self_optimization.registry.optimization_registry import OptimizationRegistry
from app.core.self_optimization.analysis.performance_analysis_engine import PerformanceAnalysisEngine
from app.core.self_optimization.monitoring.optimization_state_monitor import OptimizationStateMonitor


class SelfOptimizationOrchestrator:

    def __init__(self):

        self.registry = OptimizationRegistry()
        self.analysis = PerformanceAnalysisEngine()
        self.monitor = OptimizationStateMonitor()


    def run(self):

        registered = self.registry.register(
            "PerformanceOptimization",
            "system_optimization"
        )

        analyzed = self.analysis.analyze(
            "EnterpriseRuntime",
            [
                "Latency",
                "Throughput",
                "ResourceUsage"
            ]
        )

        state = self.monitor.update(
            "PerformanceOptimization",
            "optimized"
        )

        return {
            "status": "self_optimization_ready",
            "registry": registered,
            "analysis": analyzed,
            "state": state
        }
