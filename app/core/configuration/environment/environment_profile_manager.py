class EnvironmentProfileManager:

    def __init__(self):
        self.profiles = {}

    def create(self, name, settings):

        self.profiles[name] = settings

        return {
            "status": "profile_created",
            "profile": name,
            "settings": settings,
            "count": len(self.profiles)
        }

    def get(self, name):

        return {
            "status": "profile_loaded",
            "profile": name,
            "settings": self.profiles.get(name)
        }

    def list_profiles(self):

        return {
            "status": "profiles_available",
            "profiles": self.profiles,
            "count": len(self.profiles)
        }
