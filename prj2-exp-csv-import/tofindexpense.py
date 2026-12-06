# 2. Expense receipt CSV importer
# Requirement: A small shop imports an expense CSV and receives totals by category, while malformed
#  rows are reported without stopping the whole import. Build: Read headers, parse amounts, catch row-level 
#  conversion errors, accumulate totals in a dictionary, and write a clean summary CSV. Tools: csv, pathlib, pytest.
#   Pseudocode: for row in rows: try: totals[row['category']] += parse_amount(row['amount']); except ValueError: errors.append(row)



import csv
from pathlib import Path

base_dir= Path(__file__).parent

expense_file =base_dir / "data/expense.csv"
categoryTotal={}

with open (expense_file, "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row[0],row[1],row[2])
        #categoryTotal[row[0]]=row[2]
        if row[0] not in categoryTotal:
            categoryTotal[row[0]]=row[2]
        else:
            categoryTotal[row[0]]=int(categoryTotal[row[0]])+int(row[2])
        
print("Category wise total:")
for item in categoryTotal.items():
    print(item[0], item[1])


with open(base_dir / "data/outputSummary.csv", "w", newline='') as file:
    writer = csv.writer(file, dialect="excel")
    writer.writerows(categoryTotal)