#Tip calculator Project

print("Welcome to the tip calculator!")
bill = float(input("what was the total bill?"))
tip = int(input("How much tip would you like to give?"))
people = int(input("How many people to split the bill?"))

total_tip = bill * (tip / 100)
total_bill = bill + total_tip

bill_per_person = total_bill / people

print(f"Each person should pay: {bill_per_person}")