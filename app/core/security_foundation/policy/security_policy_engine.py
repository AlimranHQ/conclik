class SecurityPolicyEngine:

    def __init__(self):

        self.policies = {
            "graphics_design": [
                "generate",
                "analyze",
                "preview"
            ],

            "excel": [
                "read",
                "analyze"
            ],

            "word": [
                "read",
                "analyze"
            ],

            "pdf": [
                "read",
                "analyze"
            ],

            "presentation": [
                "read",
                "analyze"
            ],

            "email": [
                "read",
                "analyze"
            ],

            "calendar": [
                "read",
                "analyze"
            ],

            "contacts": [
                "read",
                "analyze"
            ],

            "knowledge": [
                "read",
                "analyze"
            ],

            "search": [
                "read",
                "analyze"
            ]
        }

    def check(self, skill, action):

        allowed_actions = self.policies.get(skill, [])

        allowed = action in allowed_actions

        return {
            "status": "policy_check_complete",
            "skill": skill,
            "action": action,
            "allowed": allowed
        }
