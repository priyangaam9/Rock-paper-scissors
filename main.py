# Create a program to play rock, paper, and scissors. 
# Use a random module to select from the given options Check whether the random guess matches the user’s answer

import random
guess = random.choice("RPS")
user_input = input("Enter R(Rock), P(Paper), or S(Scissors): ")
if guess == user_input:
    print("Your guess is correct!")
else:
    print("Your guess does not match.")

print("The answer was", guess)

