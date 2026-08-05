from app.core.executive_ai.reporting.enterprise_intelligence_reporter import EnterpriseIntelligenceReporter


result = EnterpriseIntelligenceReporter().generate()

print(result)

assert result["status"] == "enterprise_report_ready"

assert result["executive_summary"]["readiness_score"] == 100

assert result["executive_summary"]["trust_score"] == 100

print("PASS | Enterprise Intelligence Reporter")
