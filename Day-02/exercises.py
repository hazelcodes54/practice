# Type error, checking and conversion

len("Hello")

print(type(123)) #you can check the data type of a variable by simply using the type() function

#Exercise
print(type("abc"))
print(type(12345))
print(type(1.3456))
print(type(True))

#What if we want to convert a piece of data into a different data type
#AKA type conversion

print(int("123") + int("456"))

#small pause challenge
#Theres an ERROR!
#print("Number of letters in your name: " + str(len(input("Enter your name"))))


#Mathematical operators in Python
print(7 - 3)
print(3 * 2)
print(type(6 / 3)) #float 

print(6 // 3) #comes out to be an integer
print(5 //3) #what this does is: it does 5 / 3 first which 
#gives us a decimal number like 1.66666 and then it just 
#removes the .66666 and leaves us with 1

print(2**2) #raise a number to a power so 2 to the power of 2

#If you have multiple operations in a single line then
#you have to remember that there is an order of priority
#so think of PEMDAS

# ()
# **
# * OR /
# + OR -

print(3 * 3 + 3 / 3 - 3)

#Change the code so it outputs 3?

print(3 * (3 + 3) / 3 - 3) #this will give 3.0

#Number Manipulation

bmi = 84 / 1.65 ** 2
print(int(bmi)) #flooring it to the nearest whole number

print(round(bmi)) #round up

print(round(bmi, 2))

#assignment operator
score = 0
#user scores a point

score += 1
print(score)

#f-strings is an easy way to include variables inside
#a string without having to join them together using +

print("your score is " + str(score))

print(f"your score is {score}") #easier way


#BMI calculator
height = 1.65 
weight = 84

# Write your code here.
# Calculate the bmi using weight and height.
bmi = (weight / height**2)

print(bmi)