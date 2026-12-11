# Weather advice
temp = int(input("Enter a Temperature"))
if temp<0:
    print("Cold, wear a jacket")
elif temp<=25:
    print("Pleasant")
elif temp<=35:
    print("Warm")
else:
    print("Very hot, stay hydrated")