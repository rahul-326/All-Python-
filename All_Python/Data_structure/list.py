#print index
arr = [10, 20, 30, 40, 50]

print(arr)
print(arr[0])
print(arr[2])

#add elemnt 
arr = [10, 20, 30]
arr.append(40)
arr.insert(1, 15)
print(arr)

#remove and pop element
arr = [10, 20, 30, 40]

arr.remove(20)
arr.pop()
print(arr)

# all inpotant method use in one code 

# Creating a list
arr = [10, 20, 30, 40, 50]

print("Original List:", arr)

# 1. append() - Add element at the end
arr.append(60)
print("Append:", arr)

# 2. insert() - Add element at a specific index
arr.insert(1, 15)
print("Insert:", arr)

# 3. extend() - Add multiple elements
arr.extend([70, 80])
print("Extend:", arr)

# 4. remove() - Remove a particular value
arr.remove(30)
print("Remove:", arr)

# 5. pop() - Remove element by index (last by default)
arr.pop()
print("Pop:", arr)

# 6. index() - Find index of an element
print("Index of 40:", arr.index(40))

# 7. count() - Count occurrences of an element
print("Count of 10:", arr.count(10))

# 8. sort() - Sort in ascending order
arr.sort()
print("Ascending:", arr)

# 9. reverse() - Reverse the list
arr.reverse()
print("Reverse:", arr)

# 10. copy() - Copy the list
new_arr = arr.copy()
print("Copied List:", new_arr)

# 11. clear() - Remove all elements
new_arr.clear()
print("Clear:", new_arr)
