from app.core.evolutionary_intelligence.monitoring.evolution_state_monitor import EvolutionStateMonitor

monitor = EvolutionStateMonitor()

monitor.update(
    "IntelligenceEvolution",
    "completed"
)

result = monitor.list_states()

print(result)

assert result["status"] == "evolution_states_available"
assert result["states"][0]["evolved"] is True

print("PASS | Evolution State Monitor Foundation")
