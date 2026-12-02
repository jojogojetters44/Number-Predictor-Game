import random
number_found = False

x = random.randint(1,100)
total = 0

user_input = int(input("Guess the number between 1-100 "))

while True:

    user_input = int(input("Guess the number between 1-100 "))

    for i in range(1,99999999):
        
        total = total +  i
        print(f"Attempt: {total}")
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
        number_found = False
        print("Your number is bigger than the actual number")
        continue