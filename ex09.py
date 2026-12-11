#Triangle checker
a = int(input("Enter first side:"))
b = int(input("Enter second side:"))
c = int(input("Enter third side:"))

if a+b<=c or a+c<=b or b+c<=a:
    print("Not a valid triangle")
elif a==b==c:
    print("Equilateral (all equal)")
elif a==b or b==c or c==a:
    print("Isoscles")
else:
    print("Scalene")
