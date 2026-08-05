from app.core.executive_ai.demo.orchestrator.enterprise_demo_orchestrator import EnterpriseDemoOrchestrator


class EnterpriseCustomerSimulator:

    def simulate(self):

        scenarios = [

            {
                "role": "CEO",
                "question": "Why should enterprises choose Conclik?"
            },

            {
                "role": "CTO",
                "question": "How does Conclik architecture scale?"
            },

            {
                "role": "CISO",
                "question": "How does Conclik protect enterprise data?"
            },

            {
                "role": "Operations",
                "question": "Can Conclik run on enterprise infrastructure?"
            },

            {
                "role": "Procurement",
                "question": "What business value does Conclik provide?"
            }

        ]

        demo = EnterpriseDemoOrchestrator()

        results = []

        for scenario in scenarios:

            result = demo.run("enterprise")

            results.append({

                "role": scenario["role"],

                "question": scenario["question"],

                "demo_status": result["status"]

            })

        return {

            "status": "simulation_ready",

            "total_scenarios": len(results),

            "scenarios": results

        }
