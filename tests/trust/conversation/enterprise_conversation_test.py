from app.core.trust.conversation.enterprise_conversation import EnterpriseConversation

engine = EnterpriseConversation()

result = engine.respond("security")

print(result)

assert result["status"] == "conversation_ready"

print("PASS | Enterprise Conversation")
