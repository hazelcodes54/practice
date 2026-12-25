#Day 3 includes conditional statements, Logical operators, code blocks, and scope

#If-else practice
# print("Welcome to the rollercoaster!")
# height = (int(input("What is your height in cm? ")))

# if height >= 120:
#     print("Can ride! ")
# else:
#     print("Can't ride, you're too short")


#Logical operators

# height = (int(input("What is your height in cm? "))) # This right here is called assignment

# height == 120  # This means you're checking if the value on the left is equal to the value on the right


#Modulo Operator: % 

#  10 % 5 so it's asking what is the remainder after division
# 10 % 5 = 0 # because 10 / 5 = 2 and so it divides perfectly leaving a remainder of 0

#Check whether odd or even using the modulo operator

# num = int(input(("what is the number you want to pick? ")))

# if num % 2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")


# Nested if statements and elif statements

# height = (int(input("What is your height in cm? ")))

# if height >= 120:
#     print("Can ride! ")
#     age = int(input("What is your age? "))
#     if age <= 18:
#         print("Please pay $7")
#     else:
#         print("Please pay $12")
# else:
#     print("Can't ride, you're too short")


# if/elif/else


# height = (int(input("What is your height in cm? ")))

# if height >= 120:
#     print("Can ride! ")
#     age = int(input("What is your age? "))
#     if age <= 12:
#         print("Please pay $5")
#     elif age <= 18:
#         print("Please pay $7")
#     else:
#         print("Please pay $12")
# else:
#     print("Can't ride, you're too short")


# Multiple if conditions

# height = (int(input("What is your height in cm? ")))
# bill = 0

# if height >= 120:
#     print("You can ride! ")
#     age = int(input("What is your age? "))
#     if age <= 12:
#         bill = 5
#         print("Children's tickets are $5 ")
#     elif age <= 18:
#         bill = 7
#         print("Youth tickets are $7 ")
#     else:
#         bill = 12
#         print("Adult ticket's are $12 ")

#     wants_photo = input("Do you want a photo taken? Type Y for yes and N for no")
#     if wants_photo == 'Y':
#         # add $3 to their bill
#         bill += 3

#     print(f"Your final bill is ${bill}")
# else:
#     print("Sorry you can't ride, you're too short!")


# Pizza order practice

# print("Welcome to the Python Pizza Deliveries!")
# size = input("What siza pizza do you want? S, M, or L: ")
# pepperoni = input("Do you want pepperoni on your pizza? ")
# extra_cheese = input("Do you want extra cheese? ")


# small_pizza = 15
# medium_pizza = 20
# large_pizza = 25
# total_bill = 0

# if size == 'S':
#     total_bill += 15
# elif size == 'M':
#     total_bill += 20
# elif size == 'L':
#     total_bill += 25
# else:
#     print("You typed the wrong input")

# if pepperoni == 'Y':
#     if size == 'S':
#         total_bill += 2
#     else:
#         total_bill += 3

# if extra_cheese == 'Y':
#     total_bill += 1

# print(f"Your total bill is: ${total_bill}.")


# Logical Operators
# A and B  both have to be true for the whole line to be true
# C or D
# not E 

height = (int(input("What is your height in cm? ")))
bill = 0

if height >= 120:
    print("You can ride! ")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Children's tickets are $5 ")
    elif age <= 18:
        bill = 7
        print("Youth tickets are $7 ")
    elif age >= 45 and age <= 55:
        # a more simpler way to write this:
        # elif 45 <= age <= 55: 
        print("Everything is going to be ok. Free ride on us!")
    else:
        bill = 12
        print("Adult ticket's are $12 ")

    wants_photo = input("Do you want a photo taken? Type Y for yes and N for no")
    if wants_photo == 'Y':
        # add $3 to their bill
        bill += 3

    print(f"Your final bill is ${bill}")
else:
    print("Sorry you can't ride, you're too short!")