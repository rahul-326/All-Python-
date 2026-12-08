# print number 1 to 5
i = 1         #initialization
while i<=5:   #comdition 
    print(i)  #print 
    i +=1     # update 
    
# print even and odd number 1 tO 10 
i=1
while i<=10:
    if i%2==0:
        print(i, "Even")
    else:
        print(i, "Odd")
    i+=1
    
#if elif and else condition applly on the while loop 
i=1
while i <= 5:
    num =int(input("Enter number: "))
    if num >0:
        print("Positive")
    elif num <0:
        print("Negative")
    else:
        print("Zero")
    i+=1
    
#sum of nth integer number 
n = int(input("Enter number: "))
i=1
sum=0
while i<=n:
    sum=sum + i
    i+=1
print("Sum:", sum)    

# apply break condition 
i = 1
while i<=10:
    if i==5:
        break
    print(i)
    i+=1