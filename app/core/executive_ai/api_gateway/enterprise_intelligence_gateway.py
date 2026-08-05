from app.core.executive_ai.master_orchestrator.enterprise_intelligence_orchestrator import EnterpriseIntelligenceOrchestrator


class EnterpriseIntelligenceGateway:

    def request(self, service="full_intelligence"):

        intelligence = EnterpriseIntelligenceOrchestrator().run()

        if service == "dashboard":

            return intelligence["dashboard"]

        elif service == "report":

            return intelligence["report"]

        elif service == "decision":

            return intelligence["decision"]

        elif service == "recommendation":

            return intelligence["recommendation"]

        elif service == "action_plan":

            return intelligence["action_plan"]

        elif service == "execution":

            return intelligence["execution"]

        elif service == "outcome":

            return intelligence["outcome"]

        else:

            return {

                "status": "api_response_ready",

                "service": service,

                "intelligence": intelligence

            }
