# Exercise 1

count: int = 5

while count > 0:
    print(count)
    count = count - 1

print('Counter-Terrorist wins.')



# Exercise 2

pw: str = '1234fake'
tries: int = 3

while tries > 0:
    pw_check = input('Please insert password: ')
    if pw_check == pw:
        print('Welcome, Jedi!')
        break
    else:
        print('Wrong password.')
        tries -= 1
        print(f'{tries} tries left.')

if tries == 0:
    print('Locked!')