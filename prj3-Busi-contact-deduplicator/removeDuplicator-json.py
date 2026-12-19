import json
from pathlib import Path

base_dir= Path(__file__).parent
businessContacts_file =base_dir / "data/businessContacts.json"

uniqueContacts = set()

print("All contact lists:")
with open(businessContacts_file, "r") as file:
    data = json.load(file)
    for row in data:
        print(row)
        email = row.get("email")
        if email:
            uniqueContacts.add(email)
print("Contacts without duplicates:")
for item in uniqueContacts:
    print(item)