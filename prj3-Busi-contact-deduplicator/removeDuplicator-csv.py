# 3. Business contact deduplicator
# Requirement: A sales assistant cleans a contact export by normalizing email addresses 
# and retaining one record per email. Build: Read JSON or CSV, normalize whitespace/case, 
# use a set for seen keys, preserve first occurrence, and report duplicates. Tools: json, csv, re.
#  Pseudocode: key = email.strip().lower(); if key not in seen: keep(row); seen.add(key); else:

# CSV

import csv
from pathlib import Path

base_dir= Path(__file__).parent
businessContacts_file =base_dir / "data/businessContacts.csv"

uniqueContacts = set()

print("All contact lists:")
with open (businessContacts_file, "r") as file:
    heading=next(file)
    reader = csv.reader(file)
    for row in reader:
        print(row)
        uniqueContacts.add(row[2])


print("Contacts without duplicates:")
for item in uniqueContacts:
    print(item)