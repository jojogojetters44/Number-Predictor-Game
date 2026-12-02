import random
number_found = False

x = random.randint(1,100)
y = random.randint(1,50)
z = random.randint(1,20)
total = 0

def lvlHard():

    total = 0
    number_found = False
    
    while True:

        user_input = int(input("Guess the number between 1-100 "))

        for i in range(1,6):
        
            total = total +  i
            print(f"Attempt: {total}")
            if total == 5:
                print("You have used up all of your attempts")
                exit()
            break

        if x == user_input:
            number_found = True
            print(f"You have found the number {x} in {total} attempts")
            break

        elif x > user_input:
            number_found = False
            print("Your number is smaller than the actual number ")
            continue

        else:
            number_found == False
            print("Your number is bigger than the actual number")
            continue

def lvlMedium():

    total = 0
    number_found = False

    while True:

        user_input = int(input("Guess the number between 1-50 "))

        for i in range(1,8):
        
            total = total +  i
            print(f"Attempt: {total}")
            if total == 7:
                print("You used up all your attempts")
                exit()
            break

        if y == user_input:
            number_found = True
            print(f"You have found the number {y} in {total} attempts")
            break

        elif y > user_input:
            number_found = False
            print("Your number is smaller than the actual number ")
            continue

        else:
            number_found == False
            print("Your number is bigger than the actual number")
            continue

def lvlEasy():

    total = 0
    number_found = False

    while True:

        user_input = int(input("Guess the number between 1-20 "))

        for i in range(1,11):
        
            total = total +  i
            print(f"Attempt: {total}")
            if total == 10:
                print("You have used up all of your attempts")
                exit()
            break

        if z == user_input:
            number_found = True
            print(f"You have found the number {z} in {total} attempts")
            break

        elif z > user_input:
            number_found = False
            print("Your number is smaller than the actual number ")
            continue

        else:
            number_found == False
            print("Your number is bigger than the actual number")
            continue

difficulty_selector = input("What difficulty would you like you? (Hard/Medium/Easy) ")
if difficulty_selector.upper() == "HARD":
    lvlHard()

elif difficulty_selector.upper() == "MEDIUM":
    lvlMedium()

elif difficulty_selector.upper() == "EASY":
    lvlEasy()

else:
    print("I didnt get that")