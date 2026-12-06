#1. Invoice total and tax calculator
# Requirement: A freelancer enters line items, quantities, unit prices, and a tax rate; the tool prints a clearly itemized invoice total. 
# Build: Validate inputs, represent each line as a tuple or dataclass, calculate with decimal.Decimal rather than binary floats,
# and print a text invoice. Tools: decimal, dataclasses, pytest.
# Pseudocode: for item in items: subtotal += Decimal(qty) * price; tax = subtotal * rate; print(subtotal, tax, subtotal + tax)


itemName = ""
itemNo=0
totalFinalAmount=0
lineItems=[]
while itemName != "exit":
    itemNo=itemNo+1
    itemName = input("Enter your name of item of item:{0} :".format(itemNo))
    print(f"Name of item:, {itemName}!")

    if itemName == "exit":
       break

    quantityNo = input("Enter the quantity of item {0}: ".format(itemNo))
    print(f"Enter quantity, {quantityNo}!")

    price = input("Enter the unit price of item {0}: ".format(itemNo))
    print(f"price of product: {price}")

    taxRate = input("Enter the tax rate of item {0}: ".format(itemNo))
    print(f"Tax rate: {taxRate}!")
    lineItems.append([itemNo, itemName, quantityNo, price, taxRate])

#Calculate the total amount and tax for each item
for item in lineItems:
    quantity = float(item[2])
    price = float(item[3])
    taxRate = float(item[4])
    totalAmount = quantity * price
    taxAmount = totalAmount * (taxRate / 100)
    item.append(totalAmount+taxAmount)
    totalFinalAmount += totalAmount + taxAmount


for item in lineItems:
    print(f"Item {item[0]}: {item[1]} - Quantity: {item[2]}, Price: {item[3]}, Tax Rate: {item[4]}, Total Amount: {item[5]}")


print("Invoice generated successfully! and customer need to pay final total amount of: ", totalFinalAmount)