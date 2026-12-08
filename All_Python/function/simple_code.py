#def->use for create a function
#fuction_name ->name of function 
def function_name():
    # code
    print("Hello")

function_name()#call function 


#Function without parameters
def hello():
    print("Hello Rahul")
    print("Welcome to Python")

hello()
#output ->hello Rahul
#       ->Welcome to python


#Function with parameters
def add(a, b):
    print("Sum =",a+b)
add(10, 20)
add(30, 40)
#output -> sum=30
#       -> sum=70

#Function with return statement
def add(a,b):
    return a+b
ans=add(10,20)
print(ans)