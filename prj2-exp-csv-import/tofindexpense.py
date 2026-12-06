import csv

categoryTotal={}

with open ("expense.csv", "r") as file:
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


with open("CatagoryTotal.csv", "w", newline='') as file:
    writer = csv.writer(file, dialect="excel")
    writer.writerows(categoryTotal)