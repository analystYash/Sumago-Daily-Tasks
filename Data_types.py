# print("\n Display String Information")

A= "Sumago Infotech"
# print("The name of the String is:",A)
# print("Length of the string is:",len(A))
# print("First character of the string is:",A[0])
# print("Last letter of the String is:",A[-1])
# print("the Upper case of the string is:",A.upper())
# print("the Lower case of the string is:",A.lower())

# print("\nCount Character")


# for i in A:
#     count=0
#     for j in A:
#             count+=1
#     break
# print("The count of",i,"is:",count)

# print("\nCount Vowels and Consonants, Digits and Spaces")

# A=input("Enter the String:")
# print("The Name of The String is:",A)

# X="Python"
# print("Original String is:",X)
# print("Reversed String is:",X[::-1])\

# x=input("Enter the Charater String:")
# print("Character string is:",x)
# print("First Character:",x[0])
# print("Last Character:",x[-1])
# print("Frist and last character are sme or not:",x[0]==x[-1])

# b=input("Enter the Charater that you want to count:")
# print("Counr of",b,"in A is :",A.count(b))

# b=input("Enter the Charater that you want to Find:")
# print("Finf the",b,"Char in A is :",A.find(b))

# print("Replace the Sumago with SCOPE:", A.replace("Sumago", "SCOPE"))

# q="We are Learning at Sumago Infotech"
# print(q)
# words=q.split()
# x=words.remove("Learning")
# x=" ".join(words)
# print(x)

# A=input("Enter the String")
# print(A)
# print("The Normalize the Sting will be:",A.strip())

# A=input("Enter the sentence:")
# print(A)
# words=A.split()
# print("Total Number of words are:",len(words))

# A=input("Enter the Statement:")
# words=A.split()

# longest_word=""

# for word in words:
#     if len(word)>len(longest_word):
#         longest_word=word

# print("Longest word is:",longest_word)
# print("Length of WOrd is:",len(longest_word))


# A = input("Enter the Statement: ")
# words = A.split()

# shortest_word = words[0]

# for word in words:
#     if len(word) < len(shortest_word):
#         shortest_word = word

# print("Shortest word is:", shortest_word)
# print("Length of Word is:", len(shortest_word))

# a="banana"
# for ch in set(a):
#     print(ch,":",a.count(ch))

# a="the python is a the best language for the data science"
# word=a.split()
# for ch in word:
#     print(ch,":",a.count(ch))

# a=input("Enter the Palindrom:")
# print(a)
# b=a[::-1]
# if a==b:
#     print("the given",a,"is palindrom")
# else:
#     print("the given",a,"is not an a Palindrom")

# Task 17: Check Anagram
# A= input("Enter the 1st String:")
# B=input("Enter the 2nd String:")
# C=sorted(A)
# D=sorted(A)

# if C==D:
#     print("the Both Strings are same")
# else:
#     print("Both strings are not same")

# Task 18: Remove Duplicate Characters

# A=input("Enter the word:")
# print(A)

# result=""

# for ch in A:
#     if ch  not in result:
#         result=result + ch

# print("The word after the Duplicate characters are Removed:",result)

# Task 19: Find Duplicate Characters

# s=input("ENter the String:")
# print(s)
# for ch in s:
#     if ch!=" " and s.count(ch)>1:
#         if s.index(ch)==s.find(ch):
#             print(ch)

# Task 20: First Non-Repeating Character

# a= input("Enter the Word:")
# print(a)

# for i in a:
#     if i not in a:
#         print("letter is repeted")
#     else:
#         print("letter is not repetaed")

# Task 21: Capitalize Every Word

# a="python pogramming language is best for data science"
# print("Capitalized version is:",a.capitalize())
# print("Capitalized version is:",a.title())

# Task 22: Toggle Case

# a="Python Programming"
# print(a)
# b=a.upper()
# print("The toggle case will be:",b.replace("P","p"))

# Task 23: Reverse Every Word

# A= "Om is best Programmer"
# print(A[::-1])

# Task 24: Reverse Word Order

a= "Python language is very easy"
b=a.split()
print(b)
c=b[::-1]
d=" ".join(c)
print(d)

# Task 25: Swap First and Last Character

# a="python"
# print(a[-1]+a[1:-1]+a[0])

# Task 26: Basic Email Validator

# A=input("Enter the Email:")

# a=email.count("@")
# b=email.count(".")
# c=email.find("@")

# print()
