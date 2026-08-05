from app.core.executive_ai.trust_demo.trust_evidence_layer import TrustEvidenceLayer


result = TrustEvidenceLayer().demonstrate()

print(result)

assert result["status"] == "trust_evidence_ready"

assert "trust" in result

assert "evidence" in result

assert "confidence" in result

print("PASS | Trust Evidence Demonstration Layer")
