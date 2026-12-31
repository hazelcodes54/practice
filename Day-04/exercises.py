# Today we are going to learn about the random module
# Randomization
# How can we get random number?

# import random
# import my_module

# random_integer = random.randint(1, 10)
# print(random_integer)

# print(my_module.my_favorite_number) #this gets my favorite number from the other file



# generate random floating point numbers

# import random

# random_number_0_to_1 = random.random() * 10 #create floating point numbers from 0 to 10. You can put any number
# print(random_number_0_to_1)

# import random

# random_float = random.uniform(1, 10)
# print(random_float)


#coin-toss game
# import random
# random_output = random.choice(["heads", "tails"])
# print(random_output)

# Data Structures
# Lists

# fruits = [item1, item2]  can be any data type

# fruits = ["cherry", "Apple", "Pear"]

# states_in_America = ["Deleware", "Pennsylvania", "and so on..."]
# print(states_in_America[-2]) # this is going to count backwards

# states_in_America = ["Deleware", "Pennsylvania", "and so on..."]
# states_in_America[1] = "pencilvania"

# print(states_in_America)  #you can change any item in the list easily

# you can also add to the list as well
# states_in_America = ["Deleware", "Pennsylvania", "and so on..."]
# states_in_America[1] = "pencilvania"

# # add an item to the end of the list

# # states_in_America[-1] += "California"

# # or you can also write it like this using the append function:

# states_in_America.append("California")

# print(states_in_America)

# you can also use the extend function to extend the amount of lists in your items:

# states_in_America = ["Deleware", "Pennsylvania", "and so on..."]
# states_in_America[1] = "pencilvania"


# states_in_America.extend(["California", "Massachussets"])

# print(states_in_America)


# Who will pay the bill?
# import random
# friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
# # GOAL: print out a random name from this list

# friends = (random.choice(friends))
# print(friends)

# IndexErrors and working with Nested Lists
