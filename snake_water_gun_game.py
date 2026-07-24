# Snake Water Gunn Game by vedant by using python
import random
computer = random.choice(["S","W","G"])
print("Type 'S' for snake \t Type 'G' for gun \t Type 'W' for water")
you = input("Enter your choice: ")

if you == "S":
    print("You Chose Snake")
elif you == "G":                # Selection of user input
    print("You Chose Gun")        #created by vedant
elif you == "W":
    print("You Chose Water")
else:
    print("Invalid Input")

if  computer == "S":
    print("Computer Chose Snake")
elif computer == "G":
    print("Computer Chose Gun")       #selection of computer input
elif computer == "W":                 #created by vedant
    print("Computer Chose Water")
else:
    print("Invalid Input by Computer")

if(computer == you):
    print("Match Draw")
else:
    if computer == "S" and  you =="W":
        print("Computer Won!")
    elif computer == "S" and    you =="G":
        print("You Won!")
    elif computer == "G" and    you =="W":
        print("You Won!")                 # logic of the game6
    elif computer == "G" and    you =="S":
        print("Computer Won!")            # created by vedant
    elif computer == "W" and    you =="S":
        print("You Won!")
    elif computer == "W" and    you =="G":
        print("Computer Won!")
    else:
        print("Something went Wrong")
print("Hope you are Enjoying!!")          # Greetings!