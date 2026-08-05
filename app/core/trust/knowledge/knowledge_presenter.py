from pathlib import Path


class KnowledgePresenter:

    BASE = Path("docs/architecture")

    DOCUMENTS = {
        "security": "security_privacy_trust_architecture.md",
        "ai": "ai_gateway_strategy.md",
        "deployment": "deployment_scaling_operations_architecture.md",
        "memory": "memory_knowledge_data_architecture.md",
        "architecture": "conclik_master_enterprise_architecture.md"
    }

    def explain(self, topic):

        topic = topic.lower()

        filename = self.DOCUMENTS.get(topic)

        if not filename:
            return {
                "status": "unknown_topic",
                "topic": topic
            }

        path = self.BASE / filename

        if not path.exists():
            return {
                "status": "document_missing",
                "document": filename
            }

        text = path.read_text(encoding="utf-8")

        return {
            "status": "knowledge_ready",
            "topic": topic,
            "document": filename,
            "preview": text[:500]
        }
