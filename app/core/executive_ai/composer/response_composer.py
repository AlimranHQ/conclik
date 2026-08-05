class ExecutiveResponseComposer:

    def compose(self, context):

        trust = context.get("trust", {})
        presentation = context.get("presentation", {})
        document = context.get("document", {})
        capabilities = context.get("capabilities", {})

        return {
            "status": "response_ready",

            "summary": presentation.get(
                "response",
                "No presentation available."
            ),

            "trust_score": trust.get("score", 0),

            "trust_level": trust.get("level", "unknown"),

            "evidence": {

                "document": document.get("file", "unknown"),

                "approved": document.get("approved", False),

                "version": document.get("version", "unknown"),

                "capabilities": capabilities.get("total", 0)

            }

        }
