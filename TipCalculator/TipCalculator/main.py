print("Welcome to the tip calculator")
bill=float(input("Bill amount:"))
tip= int(input("Please enter the percentage of tip u would like to give: 10,15,20:"))
totalBill = bill + ((tip * bill)/100)
print(f"Total bill amount: {totalBill}")
people = int(input("How many people will split the bill?:"))
splitBill = totalBill / people
print(f"Thus share is {splitBill} ")
