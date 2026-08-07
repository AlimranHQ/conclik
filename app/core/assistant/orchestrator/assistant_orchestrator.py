from app.core.assistant.conversation.conversation_brain import ConversationBrain


class AssistantOrchestrator:

    def __init__(self):
        self.brain = ConversationBrain()

    def run(self, query):

        response = self.brain.respond(query)

        return {
            "status": "assistant_ready",
            "query": query,
            "assistant": response,
            "version": "25.0"
        }
