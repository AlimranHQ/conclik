from app.core.assistant.conversation.conversation_brain import ConversationBrain

brain = ConversationBrain()

result = brain.respond(
    "Summarize Enterprise AI weekly report"
)

print(result)

assert result["status"] == "conversation_completed"
assert result["success"] is True
assert len(result["source_modules"]) == 3

print("PASS | Conversation Brain")
