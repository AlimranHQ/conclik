from app.core.executive_ai.runtime.enterprise_intelligence_runtime import EnterpriseIntelligenceRuntime

result = EnterpriseIntelligenceRuntime().run()

print(result)

assert result["status"] == "runtime_ready"
assert result["score"] == 100

print("PASS | Enterprise Intelligence Runtime")
