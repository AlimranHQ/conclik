from app.core.configuration.manager.configuration_manager import ConfigurationManager
from app.core.configuration.secrets.secret_manager import SecretManager
from app.core.configuration.environment.environment_profile_manager import EnvironmentProfileManager


class ConfigurationOrchestrator:

    def __init__(self):

        self.config = ConfigurationManager()
        self.secrets = SecretManager()
        self.environment = EnvironmentProfileManager()


    def initialize(self):

        configuration = self.config.set(
            "service_runtime",
            "enabled"
        )

        secret = self.secrets.store(
            "SYSTEM_TOKEN",
            "enterprise_secret"
        )

        profile = self.environment.create(
            "production",
            {
                "debug": False,
                "runtime": "enterprise"
            }
        )

        return {
            "status": "configuration_ready",
            "configuration": configuration,
            "secret": secret,
            "environment": profile
        }
