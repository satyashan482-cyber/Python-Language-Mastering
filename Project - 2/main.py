
from random import randint
print("-------------------------------------------------")
print("-------------------------------------------------")
print("Welcome to the Number Guessing Game!")
print("-------------------------------------------------")
print("-------------------------------------------------")

secret_number = randint(1, 100)
print(" The computer has generated a secret number between 1 and 100. Try to guess it!")
a = -1
guesses = 1
while(a != secret_number):
    a = int(input("Guess the number: "))
    if(a >secret_number):
        print("Lower number please")
        guesses += 1
    if(a < secret_number):
        print("Higher number please")
        guesses +=1

print (f"You have guessed the number {secret_number} correctly in {guesses} attempts")