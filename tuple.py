# 1. Create a tuple with 5 numbers.
a=[5,6,7,8,9]
print(a)

# Access first and last element.
print(a[0],a[-1])

# Count occurrences of element.
z=(5,10,5,6,7,5,4,3)
print(z.count(5))

# 4. Find length of tuple.
print(len(a))

# Convert tuple to list and add element.
b=list(a)
b.append(50)
print(b)

# Find max and min values.

print(max(b),min(b))

# Find sum of elements.

c=sum(b)
print(c)

# Check if element exists.

a=20
if a in b:
    print("Element Exist")
else:
    print("element does not Exist")

# Perform tuple unpacking.

e,f,*g=b
print(e)
print(f)
print(g)

# Work with nested tuple and print elements.
m=((1,2),(4,6),(7,8))
for n in m:
    for item in n:
        print(item)