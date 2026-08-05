class SkillContext:

    def __init__(self, user="system", request=None, metadata=None):
        self.user = user
        self.request = request
        self.metadata = metadata or {}

    def export(self):
        return {
            "status": "context_ready",
            "user": self.user,
            "request": self.request,
            "metadata": self.metadata
        }
