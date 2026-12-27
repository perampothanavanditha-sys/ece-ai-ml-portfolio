print("SMART FOOF STORAGE SAFETY SYSTEM")
food_name = input("Enter food name:")
temperature = float(input("Enter fridge temperature:"))
print("\n---FOOD DETAILS---")
print("Food Name:",food_name)
print("Temperature:",temperature,"C")
if 0<=temperature<=5:
    print("Food storage Status:SAFE")
else:
    print("WARNING:Check Storage Temperature!")
if 0<=temperature<=5:
    print("Advice:Keep food refrigerated")
else:
    print("Advice:Check the refrigerator immediately")
print("Select Food Category:")
print("1.Perishable")
print("2.Non-Perishable")
category = input("Enter choice(1 or 2): ")
if category =="1":
    print("Category:Perishable Food")
elif category == "2":
    print("Category:Non-Perishable Food")
else:
    print("Invalid choice")
from datetime import date
print("\n---EXPIRY DATE CHECK---")
expiry_input = input("Enter expiry data(YYYY-MM-DD):")
expiry_date = date.fromisoformat(expiry_input)
today = date.today()
if expiry_date<today:
    print("Food Status:EXPIRED")
else:
    print("Food Status:NOT YET EXPIRED")
