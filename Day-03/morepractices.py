
print('''
                                  P
                                        F~                          /\
                                       /\                          /__\
                                      /__\                         |. |
                                      |n |                       :_|__|_:
                                    :_|  |_:               p       |. |
                                      | n|    p      p    /\       |. |
                                      |  |   /\_____/\   /__\      |. |
                                      |n |_=_|. . . .|_=_=_=_=_=_=_|. |
                                      |n |. .|  ___  |. . . . . . .|. |
                                      |n |   | |   | |             |. |
                                    __|__|___|_|___|_|_____________|__|__
                                   /          /   /                      \
''')

print("welcome to escape the haunted castle game")
choice1 = input("Do you want to go upstairs or downstairs?").lower()

if choice1 == 'upstairs':
    choice2 = input("You encountered a sleeping ghost. Do you want to sneak or run?").lower()

    if choice2 == 'sneak':
        choice3 = input("You successfully pass the ghost and find three doors. Which door do you choose? Gold, silver, or black?").lower()

        if choice3 == 'silver':
            choice4 = print("You escape the castle. You win!")
        elif choice3 == 'gold':
            print("Room full of fire. Game over!")
        elif choice3 == "black":
            print("Room full of monsters. Game over!")
        else:
            print("Invalid choice. Game over!")
    else:
        print("The ghost wakes up and catches you. Game over!")
else:
    print("you fell into a dungeon. Game over!")