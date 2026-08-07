class ServiceCommunication:

    def send(self, source, target, message):

        return {
            "status": "message_sent",
            "source": source,
            "target": target,
            "message": message,
            "delivered": True
        }
