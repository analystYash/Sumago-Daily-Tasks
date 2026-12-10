# name,city=input("Enter your name and city:").split(",")
# print("Name of the City is:",city)
# print("Name is:",name)

# Prarameters

# print("Hello",end=" ")
# print("World")

# print("Python","Java","C++", sep="|")

# print('Welcome to"{}"')

# a=10
# b=20
# print("**************************************************************************")
# print("Arithmetic Operators")
# print("**************************************************************************")

# print("Addition of a and b is:",a+b)
# print("Subtraction of a and b is:",a-b)
# print("Multiplication of a and b is:",a*b)
# print("Division of a and b is:",a/b)
# print("Remainder of a and b is:",a%b)
# print("Floor Division of a and b is:",a//b)

# print("\n**************************************************************************")
# print("Square and Cube of a and b")
# print("**************************************************************************")
# print("Square of a is:",a**2)
# print("Cube of a is:",a**3)
# print("Square of b is:",b**2)
# print("Cube of b is:",b**3)

# print("\n**************************************************************************")
# print("Even and Odd of a and b")
# print("**************************************************************************")
# n= int(input("Enter the number:"))
# print("a is even:",n%2==0)
# print("b is even:",b%2==0)
# print("a is odd:",n%2!=0)
# print("b is odd:",b%2!=0)

# print("\n**************************************************************************")
# print("Students marks Calculation")
# print("**************************************************************************")
# sub1=input("Enter the name of the Subject 1:")
# sub2=input("Enter the name of the Subject 2:")
# sub3=input("Enter the name of the Subject 3:")
# sub4=input("Enter the name of the Subject 4:")
# sub5=input("Enter the name of the Subject 5:")

# marks1=int(input(sub1+" marks is: "))
# marks2=int(input(sub2+" marks is: "))
# marks3=int(input(sub3+" marks is: "))
# marks4=int(input(sub4+" marks is: "))
# marks5=int(input(sub5+" marks is: "))

# total = marks1+ marks2+ marks3+ marks4+marks5

# print("\n**************************************************************************")
# print("Time Conversion")
# print("**************************************************************************")

# A=int(input("Enter the time in seconds:"))
# print("Time in seconds is:",A)
# B=A//3600
# print("Time in hours is:",B)
# C=(A%3600)//60
# print("Time in minutes is:",C)
# D=(A%3600)%60
# print("Time in seconds is:",D)

# print("\n**************************************************************************")
# print("Comparison Operators")
# print("**************************************************************************")

# print("\nEqual or Different")

# print("a == b:", a == b)
# print("a != b:", a != b)

# print("\n Voting Eligibility check")

# A= int(input("Enter the age of the person:"))
# print("The age of the person is:",A)
# print("The person is eligible to vote:",A>=18)

# print("\n Find the Greater Number")

# print("a is greater than b:",a>b)
# print("b is greater than a:",a<b)

# print("\n Passing marks check")
# x= int(input("Enter the marks of the Student:"))
# print("The marks of the Student is:",x)
# print("The Student is eligible to Pass:",x>=35)


# print("\n Product price check")
# x= int(input("Enter the price of the Product:"))
# print("The Price of the product is:",x)
# print("The Product is in our Budget:",x<=1000)

# print("\n**************************************************************************")
# print("Logical Operators")
# print("**************************************************************************")

# print("\nNumber range check")

# c=int(input("Enter the number:"))
# print("The number is in between 1 to 100:",c>=1 and c<=100)

# print("\n Voting Eligibility check with condition")

# B= int(input("Enter the age of the person:"))
# C= input("Enter the citizenship of the person:")    
# print("The age of the person is:",B)
# print("The citizenship of the person is:",C)
# print("The person is eligible to vote:",B>=18 and C=="indian")

# print("\nPass in both Subjects or not")

# s=int(input("Enter the marks of the Subject 1:"))
# t=int(input("Enter the marks of the Subject 2:"))
# print("The student is eligible to pass in both subjects:",s>=35 and t>=35)

# print("\nDiscount Eligibility check")

# w=int(input("Enter the amount that customer purchased:"))
# print("The amount that customer purchased is:",w)
# print("the custer is eligible for the discount:",w>=5000)

# print("\n Boolean or Not")

# e=input("Enter the value:")
# print("The value is boolean:",e==True or e==False)

# print("\n**************************************************************************")
# print("Assignment Operators")
# print("**************************************************************************")

# print("Change the variable value")
# a=int(input("Enter the Variable value:"))
# print("The value of a is:",a)
# print("The value of a after increase is:",a:=a+50)

# print("\nBank Balance Withdrawal")

# a=5000
# f=int(input("Enter the amount to withdraw:"))
# print("The amount to withdraw is:",f)
# print("Available Balance after withdrawal is:",a:=a-f)

# print("\nMultiply using Assignment Operator")

# a=5
# a*=4
# print("The multiple value of a and b is:",a)

# print("\nfloor division")

# a=100
# a//=4
# print("The floor division value of a is",a)

# print("\n Square using assignment")

# a=9
# a**=2
# print('The Square of the a is:',a)

# print("\n**************************************************************************")
# print("Membership Operators")
# print("**************************************************************************") 

# print("\n Language list search")

# lang={"Python","Java","C++","C#","JavaScript"}
# print("C" in lang)
# print("Java" in lang)

# print("Character Search ")

# name="programming"
# print("g"in name)
# print("a"in name)

# print("\nAttendence check")

# present_students={"John","Alice","Bob","Eve"}
# student_name=input("Enter the name of the student: ")
# print("The student is present:",student_name in present_students)

# print("\nDictionary Key Search")

# student_marks={"John":85,"Age":20,"Course":"Data Science"}
# x=input("Enter the key you want to search: ")
# print("The key exists in the dictionary:",x in student_marks)

# print("\n**************************************************************************")
# print("Identity Operators") 
# print("**************************************************************************")

# print("\nSame list object")

# a=[1,2,3]
# b=a
# print(a is b)

# print("\n Equality and Identity check")

# a=[1,3,5,7]
# b=[1,3,5,7]

# print(a is b)
# print(a==b)

# print("\nCheck for none")

# x=None
# print("The value of X is:", x is None)

# print("\n***************************************************************************")
# print("Bitwise Operators")  
# print("***************************************************************************")

# print("\n AND, OR, XOR Operations") 

# a=10
# b=5

# print("Bitwise AND of a and b is:",a&b)
# print("Bitwise OR of a and b is:",a|b)
# print("Bitwise XOR of a and b is:",a^b)

# print("\n bit shifting")

# a=10
# print("A is:",a)
# print("Left shift to 3 bits:",a<<3)
# print("Right shift to 2 bits:",a>>2)

# print("\n Even and Odd check using Bitwise Operator")

# a= int(input("Enter the number:"))
# print("The number is even:",a&1==0)
# print("The number is odd:",a&1==1)