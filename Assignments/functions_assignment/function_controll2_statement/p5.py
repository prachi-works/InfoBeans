# 5. Number Guessing Game
# Beginner
# Concepts: while, if-else, functions
# Requirements
# •	Generate a random number from 1 to 100.
# •	Ask the player to guess the number.
# •	Display “Too high” or “Too low.”
# •	Limit the player to seven attempts.
# •	Display the final result.
# Bonus: Add easy, medium, and hard difficulty levels with different attempt limits.
import random

def play_game():
    print('\n-----Number Guessing Game------')
    print('Guess a no. between 1 to 100')
    print('\nChoose Difficulty:')
    print('1.Easy - 7 attempts')
    print('2.Medium - 5 attempts')
    print('3.Hard - 3 attempts')

choice=input('Enter your choice:')
if choice=='1':
    max_attempts=7
elif choice=='2':
    max_attempts=5
elif choice=='3':
    max_attempts=3
else:
    print('Invalid choice')
    
number=random.randint(1,100)
attempts=0
won=False
while attempts <max_attempts:
    guess=int(input('enter your guess'))
    attempts=attempts+1

    if guess==number:
        print('Congratulations ! You guessed correctly.')
        print('No. of attempts.',attempts)
        won=True
        break
    elif guess>number:
        print('Too high! Try a small number.')
    else:
        print('Too low ! Try a bigger number.')
    print('Attempts remaining:',max_attempts-attempts)
if won==False:
    print('\nGame Over!')
    print('correct no. was',number)
play_game()

