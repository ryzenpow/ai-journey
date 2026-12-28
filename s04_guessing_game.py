import random

count: int = 1
secret: int = random.randint(1, 10)
tries: int = 2

print('Welcome to Session 4\'s Guessing Game!')
print(f'For this game, guess a number from 1 - 10! You have {tries} tries.')

while count <= tries:
    text = input('Your guess: ')
    try:
        guess = int(text)
    except ValueError:
        print('Please input a valid number!')
        continue
    if guess < 1 or guess > 10:
        print('Number outside of range!')
        continue
    if guess == secret:
        print(f'You got it right in [{count}] tries!')
        break
    elif guess > secret:
        print('Too high!')
        print(f'Tries left: {tries - count}')
    else:
        print('Too low!')
        print(f'Tries left: {tries - count}')
    count += 1


print(f'The secret number was: {secret}')