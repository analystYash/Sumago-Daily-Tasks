print("Student Report")

name=input("Enter the Name of Student:")
rollno=int(input("Enter the Roll no of the Student:"))
age=int(input("Enter the Age of the Student:"))
sub1=input("Enter the name of the Subject 1:")
sub2=input("Enter the name of the Subject 2:")
sub3=input("Enter the name of the Subject 3:")
sub4=input("Enter the name of the Subject 4:")
sub5=input("Enter the name of the Subject 5:")

marks1=int(input(sub1+" marks is: "))
marks2=int(input(sub2+" marks is: "))
marks3=int(input(sub3+" marks is: "))
marks4=int(input(sub4+" marks is: "))
marks5=int(input(sub5+" marks is: "))

total = marks1+ marks2+ marks3+ marks4+marks5

Percentage=(total/500)*100


print("Student Report")
print("****************************************************************")
print("Name of the Student is:",name)
print("****************************************************************")
print("Roll no of Student is",rollno)
print("****************************************************************")
print("Age of the Student is",age)
print("****************************************************************")
print("Names of the Subjects are",sub1,sub2,sub3,sub4,sub5)
print("****************************************************************") 
print("Marks obtained in",sub1,"is",marks1)
print("Marks obtained in",sub2,"is",marks2)
print("Marks obtained in",sub3,"is",marks3)
print("Marks obtained in",sub4,"is",marks4)
print("Marks obtained in",sub5,"is",marks5)
print("****************************************************************")
print("Total marks obtained is",total)
print("****************************************************************")
print("Percentage of Student is",Percentage)
