class EvidenceCollector:

    MAP = {
        "business_value": {
            "documents": ["conclik_master_enterprise_architecture.md"],
            "trust": True,
            "capabilities": True
        },
        "security": {
            "documents": ["security_privacy_trust_architecture.md"],
            "trust": True,
            "capabilities": False
        },
        "integration": {
            "documents": ["api_integration_communication_architecture.md"],
            "trust": False,
            "capabilities": True
        },
        "ai_capability": {
            "documents": ["ai_gateway_strategy.md"],
            "trust": False,
            "capabilities": True
        },
        "general": {
            "documents": [],
            "trust": False,
            "capabilities": False
        }
    }

    def collect(self, intent):

        evidence = self.MAP.get(intent, self.MAP["general"])

        return {
            "status": "evidence_ready",
            "intent": intent,
            **evidence
        }
