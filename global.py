# Guess game
import random
secretNumber = random.randint(1,20)
print("I'm thinking of a number between 1 and 20")

guess = 0
guessesTaken = 0
for guessesTaken in range(1,7):
    while True:
        try:
            print('Take a guess.')
            guess = int(input())
            break
        except ValueError:
            print('You must supply an integer')
    if guess < secretNumber:
        print('Your guess is too low')
    elif guess > secretNumber:
        print('Your guess is too high')
    else:
        break

if guess == secretNumber:
    print('Good job! You guessed my number in ' + str(guessesTaken) + ' guesses!')
else:
    print('Nope. The number I was thinking of was ' + str(secretNumber))









