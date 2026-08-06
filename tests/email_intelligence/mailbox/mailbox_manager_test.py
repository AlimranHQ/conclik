from app.core.email_intelligence.mailbox.mailbox_manager import MailboxManager

manager = MailboxManager()

manager.open("Inbox")
manager.add_email("Inbox", "Enterprise AI Weekly Report")

result = manager.info("Inbox")

print(result)

assert result["status"] == "mailbox_ready"
assert "Enterprise AI Weekly Report" in result["mailbox"]["emails"]

print("PASS | Mailbox Manager")
