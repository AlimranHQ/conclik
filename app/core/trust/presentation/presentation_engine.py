class PresentationEngine:

    RESPONSES = {
        "why": (
            "Conclik AI OS provides secure, scalable, enterprise-ready AI "
            "automation with transparent governance and multi-model support."
        ),
        "security": (
            "Conclik follows Zero Trust architecture, data sovereignty, "
            "audit logging and human approval for critical actions."
        ),
        "ai": (
            "Conclik supports multiple AI providers through an abstraction "
            "layer, allowing OpenAI, Claude, Llama and private models."
        ),
        "integration": (
            "Conclik integrates through APIs, webhooks and enterprise "
            "connectors without requiring existing systems to be replaced."
        )
    }

    def answer(self, topic: str):

        topic = topic.lower()

        return {
            "status": "presentation_ready",
            "topic": topic,
            "response": self.RESPONSES.get(
                topic,
                "I can explain my architecture, security, capabilities and enterprise value."
            )
        }
