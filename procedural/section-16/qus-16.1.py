# number guessing game
import random

computer_secret_pick = random.randint(1,100)
number_of_attempts = 0
print("Computer has choosen a number, guess yours! ")
while True:
    your_pick = input("Enter your number ==> ")

    if(your_pick == "exit"):
        print(f"Game end, your attempts {number_of_attempts}")
        break

    your_pick = int(your_pick)
    difference = your_pick - computer_secret_pick

    if difference < 0 and difference in range ():
        print("Guess higher")
        number_of_attempts += 1

    elif difference > 0:
        print("Guess lower")
        number_of_attempts += 1

    else :
        print(f"Bingo you guessed the number {computer_secret_pick} in {number_of_attempts} of attempts!")
        break
