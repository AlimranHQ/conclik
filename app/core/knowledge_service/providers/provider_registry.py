class ProviderRegistry:

    def providers(self):

        return {

            "architecture": "ArchitectureProvider",

            "security": "SecurityProvider",

            "deployment": "DeploymentProvider",

            "ai": "AIStrategyProvider",

            "governance": "GovernanceProvider",

            "future_vector": "VectorKnowledgeProvider",

            "future_memory": "EnterpriseMemoryProvider"

        }
