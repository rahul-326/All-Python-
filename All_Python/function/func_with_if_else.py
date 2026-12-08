#if and else condition 
def check(num):
    if num % 2==0:
        print("Even number")
    else:
        print("Odd number")
check(10)
check(7)

#if elif and else condition 
def check(num):
    if num<0:
        print("negative")
    elif num>0:
        print("positive")
    else:
        print("number is zero")
        
#find square and cube 
def square(n):
    return n*n
def cube(n):
    return n*n*n
print("square=",square(4))
print("cube=",cube(4))