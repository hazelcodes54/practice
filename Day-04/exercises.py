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
import random
random_output = random.choice(["heads", "tails"])
print(random_output)