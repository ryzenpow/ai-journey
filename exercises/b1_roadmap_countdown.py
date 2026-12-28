import time

sessions = 135

print('Let\'s count your Roadmap sessions!')

name = input('First, what\'s your name? ')

def get_number(question, low, high):
    while True:
        answer = input(question)
        try:
            number = int(answer)
        except ValueError:
            print('Please input a whole number.')
            continue
        if low <= number <= high:
            return number
        print(f'Please input a whole number from {low} to {high}.')

def check():
    print('Checking your progress...')
    time.sleep(3)

def plural(count, word):
    return f'{count} {word}' if count == 1 else f'{count} {word}s'

print(f'How many sessions done, {name}?')
done = get_number('Answer: ', 0, sessions)
check()

remaining = sessions - done
print(f'Great! That\'s only {plural(remaining, "session")} left!')
time.sleep(1.5)
print(f'That means you are {done / sessions * 100:.1f}% done!')
time.sleep(3)

if remaining == 0:
    print(f'Amazing, {name}, you have finished all {sessions} sessions! Well done!')
else:
    print(f'And how many sessions do you plan to do each week, {name}?')
    plan = get_number('Answer: ', 1, remaining)
    check()

    weeks = (remaining + plan - 1) // plan
    print(f'At {plural(plan, "session")} a week, you will finish in {plural(weeks, "week")}.')
    print('Stay motivated, every session brings you closer to the finish!')
