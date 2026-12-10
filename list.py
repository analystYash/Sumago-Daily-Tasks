# 1) my_list = [10, 20, 30, 40, 50]
# Perform following operations on given list
# Access Elements: Print the third element.
# List Length: Print the number of elements in the list
# Check if Empty: Write a code to check is list empty.

# l=[10,20,30,40,50]
# print(l[2])
# print(len(l))
# if len(l)==0:
#     print("List is Empty")
# else:
#     print("List is not Empty")


# 2)y_list = [10, 20, 30, 40, 50]
# Perform following list manipulation operations on given list
# Change Element: Change the second element of a list to 200 and print the
# updated list.
# Append Element: Add 600 o the end of a list and print the new list.
# Insert Element: Insert 300 at the third position (index 2) of a list and
# print the result.
# Remove Element (by value): Remove 600 from the list and print the list.
# Remove Element (by index): Remove the element at index 0 from the list print
# the list.

# y=[10,20,30,40,50]
# y.insert(2,200)
# print(y)
# y.append(600)
# print(y)
# y.insert(3,300)
# print(y)
# y.pop()
# print(y)
# y.pop(0)
# print(y)

# 3)Calculate and print the sum and average of all numbers in a list.
# Given:
# my_list = [10, 20, 30, 40, 50]

# m=[10,20,30,40,50]
# n=sum(m)
# print(n)
# o= n/len(m)
# print(o)

# 4)Find and print the largest and smallest number in a list [8, 2, 15, 1, 9]

# l=[8,2,15,1,9]
# print(max(l))
# print(min(l))

# 5)Count and print how many times 'Football' appears in list.
# Given:
# sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis'].

# sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis']

# print("Count of Football is:",sports.count('Football'))

# 6)Combine given two lists into a single list and print it.
# Given:
# list_a = [1, 2]
# list_b = [3, 4]

# a = [1, 2]
# b = [3, 4]
# print(a+b)

# 7)Write a program to add item 7000 after 6000 in the following Python List
# Given:

# l = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
# l[2][2].append(7000)
# print(l)

# 8)Write a program to count the number of items stored in a list.
# Hint

# num = [23, 34, 'Hello', 32, 56]
# print(len(num))

# 9)Write a program to reverse a list in Python.
# Hint
# num = [23, 34, 'Hello', 32, 56]
# num.reverse()
# print(num)

# 10)Write a program to find value 20 in the list, and if it is present,
# replace it with 200. Only update the first occurrence of an item.
# Given:

# l = [5, 10, 15, 20, 25, 50, 20]

# if 20 in l:
#     a=l.index(20)
#     l[a]=200
# print(l)