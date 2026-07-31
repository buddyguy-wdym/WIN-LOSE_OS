import os
import random
a = random.randint(0, 10)
print("Guess a number between 0 and 10 to win or lose your Desired PATH!") #DISCRIPTION
print("You have 3 chances to guess the correct number!") #RULES
print("If you guess wrong, your Desired PATH will be deleted!") #OUTCOME
guess = int(input("Guess a number to win or lose your Desired PATH: "))
if guess != a:
    guess = int(input("Your Second Chance! Guess again(Noob)!: "))
if guess != a:
    guess = int(input("Your LAST Chance! Guess again(BOT)!: "))
if guess == a:
        print("You guessed it right! You win your Desired PATH!")
else:
    path = r" " #Add Your PATH on LINE #If you Want your SYSTEM on line then COPY-PASTE c:\\Windows\\System32 - JUST COPY-PASTE 
    os.system(f'powershell -Command "Remove-Item -LiteralPath \'{path}\' -Force -Recurse"')
if a != guess:
     print("You Lost Your Desired PATH DumbAss Loser!, NO kidding!") #Believe Me its fucking to hard!
