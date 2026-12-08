# print counting range 1->6

for i in range(1, 6):
    print(i)
    
    
#print even number 
#range(start, stop, step)
for i in range(2, 11, 2):
    print(i)
  
 #if and else condition in for loop
for i in range(1, 6):
    if i % 2 == 0:
        print(i, "Even")
    else:
        print(i, "Odd")

#positive negative 
arr = [10, -5, 0, 20, -8]
for i in arr:
    if i<0:
        print("number is negative")
    elif i==0:
        print("number are neutral")
    else:
        print("number are positive ")   