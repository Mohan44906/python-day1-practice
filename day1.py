# Print Your Name
print('name:Mohan\nAge:21\ncollege:AITS')

# addition program
a=int(input("Enter 'a' value:"))
b=int(input("Enter 'b' value:"))
print(f"addition : {a+b}")
print(f"subtraction : {a-b}")
print(f"multiplication : {a*b}")
print(f"division : {a/b}")


a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
print(f"addition :{a+b}\nsubtraction : {a-b}\nmultiplication : {a*b}\ndivision : {a%b}") 

# Square of Number
square=int(input("Enter value:"))
print(f"The square of given number is : {square*square}")

# Cube of Number

number = int(input('Enter number :'))
print(f"Cube of give number is : {number**3}")


# Area of rectangle
length=int(input("Enter length :"))
width=int(input("Enter width :"))

print(f"Area of rectangle : {length*width}")

# Area of Circle

r=int(input("Enter radius : "))
A=3.14*(r**2)
print(f"Area of Circle : {A}")

#  Celsius to Fahrenheit

Celsius=int(input("Enter Celsius : "))
f=((9/5)*Celsius)+32
print(f)

# Swap Two Variables

a=5
b=10
print(f"Before:{a,b}")
a,b=b,a
print(f"After swap:{a,b}")


# Input/Output Logic

# User Greeting Program

name,age=input("Enter name : "),input("Enter age : ")
print(f"Hello {name}, you are {age} years old.")


# Marks Average Calculator
english=int(input("Enter english marks : "))
telugu=int(input("Enter telugu marks : "))
hindhi=int(input("Enter hindhi marks : "))
avg= (english+telugu+hindhi)/3
print(f"Average marks: {avg}")

# Simple Interest Calculator

P=int(input("Enter principal : "))
R=int(input("Enter rate : "))
T=int(input("Enter time : "))
SI = (P*R*T)/100
print(SI)

# BMI Calculator

weight = int(input("Enter weight : "))
height = float(input("Enter height : "))
BMI= (weight/(height**2))
print(BMI)


# Mini Project 1 — Student Bio Generator

name=input("Enter name:")
age=int(input("Enter age:"))
college=input("Enter name:")
branch=input("Enter name:")
print("------STUDENT PROFILE------")
print(f"Name: {name}\nAge: {age}\ncollege: {college}\nBranch: {branch}")

# Mini Project 2 — Shopping Bill Calculator
product_name=input("Enter product :  ")
quantity=int(input("Enter quantity : "))
price=int(input("Enter price : "))
Total=quantity*price
print(f"Final bill: {Total}")



t=int(input("Enter telugu marks : "))
h=int(input("Enter hindi marks : "))
e=int(input("Enter english marks : "))
m=int(input("Enter maths marks : "))
s=int(input("Enter science marks : "))
total=t+h+e+m+s
average=total/5
percentage=(total/500)*100
print(f"Total of 5 subjects : {total}")
print(f"Average of 5 subjects : {average}")
print(f"percentage : {percentage:.2f}%")
if percentage >= 90:
    print("Grade: A+")
elif percentage >= 75:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 35:
    print("Grade: C")
else:
    print("Fail")


