class AgentRegistry:

    def __init__(self):
        self.agents = {}

    def register(self, name, role):

        self.agents[name] = {
            "role": role,
            "active": True
        }

        return {
            "status": "agent_registered",
            "agent": name,
            "role": role,
            "total_agents": len(self.agents)
        }

    def list_agents(self):

        return {
            "status": "registry_ready",
            "agents": self.agents,
            "count": len(self.agents)
        }
