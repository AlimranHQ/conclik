class AuthenticationMiddleware:

    def authenticate(self, token):

        authorized = token == "enterprise_token"

        return {
            "status": "authentication_completed",
            "authorized": authorized,
            "token": token
        }
