matric = int(input("Enter matric marks"))
inter = int(input("Enter inter marks"))
test = int(input("Enter test marks"))

if (matric >= 60 and inter >= 50) or test >= 70:
 print("Eligible")
else:
 print("not eligible")