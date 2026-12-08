#apply set ...set->{ }
arr = {10, 20, 30, 20, 10}
print(arr)


#add remove elemnt 
arr = {10, 20, 30}
arr.add(40)
arr.remove(20)
print(arr)

#set operation
 
a={1,2,3,4}
b = {3,4,5,6}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))

#All inportance method in one code 

# Creating a set
s = {10, 20, 30, 40, 50}

print("Original Set:", s)

# 1. add() - Add one element
s.add(60)
print("Add:", s)

# 2. update() - Add multiple elements
s.update([70, 80, 90])
print("Update:", s)

# 3. remove() - Remove a particular element
s.remove(30)
print("Remove:", s)

# 4. discard() - Remove element if present
s.discard(40)
print("Discard:", s)

# 5. pop() - Remove an arbitrary element
x = s.pop()
print("Popped Element:", x)
print("After Pop:", s)

# 6. copy() - Copy the set
new_set = s.copy()
print("Copy:", new_set)

# 7. union() - Combine two sets
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union:", a.union(b))

# 8. intersection() - Find common elements
print("Intersection:", a.intersection(b))

# 9. difference() - Elements present in a but not b
print("Difference:", a.difference(b))

# 10. symmetric_difference() - Elements not common
print("Symmetric Difference:", a.symmetric_difference(b))

# 11. issubset() - Check if a is subset of b
print("Subset:", a.issubset(b))

# 12. issuperset() - Check if a contains b
print("Superset:", a.issuperset(b))

# 13. isdisjoint() - Check if sets have no common elements
print("Disjoint:", a.isdisjoint(b))

# 14. clear() - Remove all elements
new_set.clear()
print("Clear:", new_set)
