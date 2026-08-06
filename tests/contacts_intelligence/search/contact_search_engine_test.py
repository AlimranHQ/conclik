from app.core.contacts_intelligence.search.contact_search_engine import ContactSearchEngine

engine = ContactSearchEngine()

contacts = [
    {
        "name": "Enterprise Admin",
        "email": "admin@enterprise.com"
    },
    {
        "name": "John Smith",
        "email": "john@example.com"
    }
]

result = engine.search(
    contacts,
    "Enterprise"
)

print(result)

assert result["status"] == "contacts_found"
assert result["count"] == 1

print("PASS | Contact Search Engine")
