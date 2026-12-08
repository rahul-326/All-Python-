#nested loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

#pattern use by nested loop 
for i in range(1, 5):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# in while loop 
i=1
while i<=3:
    j=1
    while j<=3:
        print(i,j)
        j +=1
    i += 1