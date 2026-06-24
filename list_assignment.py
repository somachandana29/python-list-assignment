# 1. create a new list containing the numbers 1 through 5 and print it.

list1 = [1, 2, 3, 4, 5]
print(list1)

# 2. append the number 6 to the end of the list and print the updated list.

list1 = [1, 2, 3, 4, 5]
list1.append(6)
print(list1)

# 3. insert the number 0 at the beginning of the list and print the updated list.

list1 = [1, 2, 3, 4, 5]
list1.insert(0, 0)
print(list1)

# 4. remove the first occurrence of the number 2 from the list and print the updated list.

list1 = [1, 2, 3, 4, 5]
list1.remove(2)
print(list1)

# 5. sort the list in ascending order and print it.

list1 = [5, 3, 1, 4, 2]
list1.sort()
print(list1)

# 6. use list indexing to print the third element of the list.

list1 = [1, 2, 3, 4, 5]
print(list1[2])

# 7. create a copy of the list using slicing and print the copied list.

list1 = [1, 2, 3, 4, 5]
copy_list = list1[:]
print(copy_list)