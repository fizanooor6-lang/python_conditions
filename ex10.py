#Mobile package
balance=int(input("Enter balance"))
price = int(input("Enter price"))
if balance>=price:
    remaining = balance-price
    print("“Package activated")
    print(" remaining balance",remaining)
else:
 needed = price-balance
print("Insufficient balance","need:Rs",needed,"more")
    
