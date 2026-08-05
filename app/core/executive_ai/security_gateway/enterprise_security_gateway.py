from app.core.executive_ai.api_gateway.enterprise_intelligence_gateway import EnterpriseIntelligenceGateway


class EnterpriseSecurityGateway:

    def authorize(self, request):

        allowed_services = [

            "full_intelligence",

            "dashboard",

            "report",

            "decision",

            "recommendation",

            "action_plan",

            "execution",

            "outcome"

        ]


        service = request.get(
            "service",
            "full_intelligence"
        )


        authorized = service in allowed_services


        if authorized:

            response = EnterpriseIntelligenceGateway().request(service)

        else:

            response = {

                "status": "access_denied",

                "service": service

            }


        return {

            "status": "secure_gateway_ready",

            "authorized": authorized,

            "audit": "enabled",

            "service": service,

            "response": response

        }
