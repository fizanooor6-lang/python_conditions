# Shop discount
bill = float(input("Enter a bill amount"))

if bill >= 5000:
    dicount = bill*0.10
elif bill >= 2000:
    dicount = bill*0.5
else:
    discount = 0
    pay = bill - discount
    print("Discount:",discount)
    print("Pay:",pay)