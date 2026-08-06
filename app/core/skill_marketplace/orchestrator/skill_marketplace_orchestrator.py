from app.core.skill_marketplace.registry.skill_registry import SkillRegistry
from app.core.skill_marketplace.versioning.skill_version_manager import SkillVersionManager
from app.core.skill_marketplace.dependency.skill_dependency_manager import SkillDependencyManager
from app.core.skill_marketplace.installer.skill_installer import SkillInstaller
from app.core.skill_marketplace.activation.skill_activation_manager import SkillActivationManager


class SkillMarketplaceOrchestrator:

    def __init__(self):
        self.registry = SkillRegistry()
        self.version = SkillVersionManager()
        self.dependency = SkillDependencyManager()
        self.installer = SkillInstaller()
        self.activation = SkillActivationManager()

    def deploy(self, name, version, author, capabilities, dependencies):

        self.registry.register(
            name,
            version,
            author,
            capabilities
        )

        self.version.register(
            name,
            version
        )

        self.dependency.register(
            name,
            dependencies
        )

        self.installer.dependency = self.dependency
        self.installer.install(name)

        self.activation.activate(name)

        return {
            "status": "marketplace_deployment_complete",
            "skill": name,
            "version": version,
            "active": True
        }
