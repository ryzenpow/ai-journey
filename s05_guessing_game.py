import random

tries = 5

print('Welcome to Session 5\'s Guessing Game! Let\'s up the ante!')

def get_guess(mode):
    while True:
        text = input(f'Guess the number from 1 to {mode}: ')
        if text.isdigit() and 1 <= int(text) <= mode:
            return int(text)
        print(f'Please type a whole number from 1 to {mode}.')

def check_guess(guess, secret):
    if guess > secret:
        print('Too high!')
        return False
    elif guess < secret:
        print('Too low!')
        return False
    print('Correct!')
    return True

def play_again():
    answer = input('Play again? (y) or (n): ').lower()
    if answer == 'y':
        return True
    elif answer == 'n':
        return False
    else:
        print('Answer with valid y or n.')
        return play_again()

def main():
    mode_choose = input('Choose the difficulty: (e)asy or (h)ard: ').lower()
    while mode_choose != 'e' and mode_choose != 'h':
        print('Please enter e or h.')
        mode_choose = input('Choose the difficulty: (e)asy or (h)ard: ').lower()
    if mode_choose == 'e':
        mode = 10
    else:
        mode = 50
    secret = random.randint(1, mode)
    count = 1
    while count <= tries:
        guess = get_guess(mode)
        if check_guess(guess, secret):
            print(f'You got it in {count} tries!')
            return
        count += 1
    print(f'Out of tries! The number was {secret}')

main()
while play_again():
    main()
print('Thanks for playing!')