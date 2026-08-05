from app.core.executive_ai.evidence.evidence_collector import EvidenceCollector

engine = EvidenceCollector()

print(engine.collect("security"))
print(engine.collect("business_value"))

print("PASS | Evidence Collector")
