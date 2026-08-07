from app.core.autonomous_execution.self_monitoring_execution_pipeline import SelfMonitoringExecutionPipeline

engine = SelfMonitoringExecutionPipeline()

result = engine.run()

print(result)

assert result["status"] == "self_monitoring_execution_ready"
assert result["supervision"]["status"] == "execution_supervision_completed"

print("PASS | Self Monitoring Execution Pipeline")
