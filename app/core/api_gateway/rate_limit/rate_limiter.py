class RateLimiter:

    def check(self, user, limit=100):

        return {
            "status": "rate_limit_checked",
            "user": user,
            "limit": limit,
            "allowed": True
        }
