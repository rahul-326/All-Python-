# fibo 
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))

# print 5 to 1
def printnum(n):
    if n == 0:
        return
    print(n)
    printnum(n - 1)
printnum(5)

# print 1 to n
def printnum(n):
    if n == 0:
        return

    printnum(n - 1)
    print(n)

printnum(5)


#Fibonacci series using recursion
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
for i in range(7):
    print(fibonacci(i),end=" ")
    
#rev string
def reverse(s):
    if len(s)==0:
        return ""

    return reverse(s[1:])+s[0]
print(reverse("Rahul")) 
    