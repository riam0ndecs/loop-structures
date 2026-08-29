#Implement a guessing game: generate a random number between 1 and 100 and ask the user to guess until they get it right,
#telling them “higher” or “lower” with each attempt.
import random
n = random.randint(1,100)
att = 10

nuser = -1
while nuser != n:
    nuser = int(input("Enter a number:"))
    if att == 0:
        print("You Lost!")
        print(f"The number was {n}")
        exit()
    elif nuser == n:
        print(f'You Guessed the Number!\n You guessed in {11 - att} attempts!')
    elif nuser > n:
        print("Try a lower number!")
    elif nuser < n:
        print("Try a higher number!")

    att -= 1