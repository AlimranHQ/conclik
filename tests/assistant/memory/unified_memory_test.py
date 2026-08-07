from app.core.assistant.memory.unified_memory import UnifiedMemory

memory = UnifiedMemory()

memory.store("pdf", {"documents": 12})
memory.store("email", {"emails": 45})

result = memory.recall()

print(result)

assert result["status"] == "memory_ready"
assert result["total_modules"] == 2

print("PASS | Unified Memory Layer")
