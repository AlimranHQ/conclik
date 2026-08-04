from app.core.integration.system_integrator import SystemIntegrator
from app.core.integration.health_checker import HealthChecker
from app.core.integration.dependency_validator import DependencyValidator
from app.core.integration.runtime_validator import RuntimeValidator


class IntegrationCoordinator:
    def __init__(self):
        self.system_integrator = SystemIntegrator()
        self.health_checker = HealthChecker()
        self.dependency_validator = DependencyValidator()
        self.runtime_validator = RuntimeValidator()

    def status(self):
        return {
            "system_integrator": self.system_integrator.status(),
            "health_checker": self.health_checker.status(),
            "dependency_validator": self.dependency_validator.status(),
            "runtime_validator": self.runtime_validator.status(),
        }
