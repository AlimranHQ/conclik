from app.core.executive_ai.simulation.enterprise_customer_simulator import EnterpriseCustomerSimulator


class ResponseEvaluationEngine:

    def evaluate(self):

        simulation = EnterpriseCustomerSimulator().simulate()

        total = simulation.get("total_scenarios", 0)

        passed = 0

        evaluations = []

        for scenario in simulation["scenarios"]:

            success = (
                scenario.get("demo_status")
                == "enterprise_demo_ready"
            )

            if success:
                passed += 1

            evaluations.append({

                "role": scenario["role"],

                "question": scenario["question"],

                "status": "passed" if success else "failed"

            })

        readiness = int(
            (passed / total) * 100
        ) if total else 0


        return {

            "status": "evaluation_ready",

            "total_tests": total,

            "passed": passed,

            "readiness_score": readiness,

            "evaluations": evaluations

        }
