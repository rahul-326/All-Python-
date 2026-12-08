#Handle zero
try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
    
#
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")
    
#use raise 
a=int(input("Enter a number :"))
b=int (input("enter second number :"))

if(b==0):
    raise ZeroDivisionError("hey our program is not meant to divide number by zero")
else:
    print(f"The division a/b is {a/b}")