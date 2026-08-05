from app.core.executive_ai.demo.orchestrator.enterprise_demo_orchestrator import EnterpriseDemoOrchestrator


result = EnterpriseDemoOrchestrator().run()

print(result)

assert result["status"] == "enterprise_demo_ready"

assert "presentation" in result

assert "trust_evidence" in result

print("PASS | Enterprise Demo Orchestrator")
