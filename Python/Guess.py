import random

num = random.randint(1, 10)
guess = input("\nGuess a number between 1 and 10: ")
guess = int(guess)
if guess >= 1 and guess <= 10:
    if guess == num:
        print("you won\n")
        print(f"the number was {num}\n")
    else:
        print("you lost\n")
        print(f"the number was {num}\n")
