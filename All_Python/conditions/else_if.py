"""
age = 18
if age > 18:
    print("You are eligible to vote")
elif age < 18:
    print("you are not eligible for vote")
else:
    print("you are ready for next year")
    """
    
    
# Nested 
age = int(input("Enter age: "))

if age >= 18:
    if age >= 21:
        print("Eligible for both conditions")
    else:
        print("Eligible for voting only")
else:
    print("Not eligible")