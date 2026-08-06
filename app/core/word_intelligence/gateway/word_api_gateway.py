from app.core.word_intelligence.security.word_security import WordSecurity


class WordAPIGateway:

    def __init__(self):
        self.security = WordSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "word_api_blocked",
                "security": security
            }

        return {
            "status": "word_api_ready",
            "authorized": True,
            "security": security
        }
