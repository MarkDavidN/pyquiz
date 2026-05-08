#write a program that prompts the user to enter the base an height of a triangle and returns its area
# print("enter base ")
# base=int(input())
# print("enter height ")
# height=int(input())
# area=0.5*base*height
# print(area)
import email

# #TASK 2prompt the user for a number check whether its even or odd
# print("enter number  ")
# num = int(input())
# if num % 2 == 0:
#     print("even")
# else:
#     print("odd")


#TASK3write a program which gets a phone number from a form input or terminal.validates the phone by checking if it starts with +254,07or 7,convert number to 254
# phoneno=(input("hello enter your phone number"))
# if phoneno.startswith('07'):
#     print(f"+254{phoneno[1:]}")
# elif phoneno.startswith('7'):
#     print(f'+254{phoneno}')
# elif phoneno.startswith('254'):
#     print(f'+{phoneno}')
# else:
#     print("invalid phone number")

#
# TASK4 WRITE A PROGRAM THAT ACCEPTS AN EMAIL.VALIDATE THE EMAIL BY CHECKING IF IT CONTAINS@ AND.
# Email=input("Enter your Email here: ")
# if '@'in Email and'.' in Email:
#     print("valid email")
# else:
#     print("invalid email")
#


#TASK5  implement a program that takes 3 user inputs from the terminal and stores them in 3 variables.return the larrrgest of the three
x=int(input("Enter your number here: "))
y=int(input("Enter your number here: "))
z=int(input("Enter your number here: "))
max=max(x,y,z)
print(max)