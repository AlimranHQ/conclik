class IntentAnalyzer:

    def analyze(self, message: str):

        text = message.lower()

        if any(word in text for word in ["why", "benefit", "use"]):
            intent = "business_value"

        elif any(word in text for word in ["security", "privacy", "protect"]):
            intent = "security"

        elif any(word in text for word in ["integrate", "integration", "api", "erp", "crm"]):
            intent = "integration"

        elif any(word in text for word in ["ai", "model", "llm", "openai", "claude"]):
            intent = "ai_capability"

        else:
            intent = "general"

        return {
            "status": "intent_identified",
            "intent": intent,
            "confidence": 0.95
        }
