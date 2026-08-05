from app.core.executive_ai.simulation.enterprise_customer_simulator import EnterpriseCustomerSimulator


result = EnterpriseCustomerSimulator().simulate()

print(result)

assert result["status"] == "simulation_ready"

assert result["total_scenarios"] == 5

print("PASS | Enterprise Customer Simulator")
