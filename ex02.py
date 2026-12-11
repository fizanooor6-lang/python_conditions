#task2 Voting eligibility
age= int(input("Enter a age"))
if age>18:
    print("Eligible to vote")
else:
    years = 18-age
    print("not eligible,wait",years,"more years") 
  