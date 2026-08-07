class AgentCommunicationBus:

    def send(self, source, target, message):

        return {
            "status": "message_delivered",
            "source": source,
            "target": target,
            "message": message,
            "delivered": True
        }
