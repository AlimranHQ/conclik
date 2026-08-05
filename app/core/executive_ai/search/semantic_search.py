class SemanticSearch:

    TOPIC_MAP = {

        "security": [
            "security",
            "privacy",
            "protect",
            "protection",
            "safe",
            "trust",
            "zero trust",
            "data"
        ],

        "memory": [
            "memory",
            "knowledge",
            "remember",
            "conversation",
            "history"
        ],

        "deployment": [
            "deployment",
            "cloud",
            "aws",
            "azure",
            "gcp",
            "scale",
            "scaling",
            "kubernetes"
        ],

        "ai": [
            "ai",
            "llm",
            "model",
            "openai",
            "claude",
            "gemini",
            "llama"
        ]

    }

    def search(self, query):

        text = query.lower()

        for topic, words in self.TOPIC_MAP.items():

            for word in words:

                if word in text:

                    return {
                        "status": "topic_identified",
                        "topic": topic,
                        "confidence": 0.96
                    }

        return {
            "status": "topic_identified",
            "topic": "architecture",
            "confidence": 0.70
        }
