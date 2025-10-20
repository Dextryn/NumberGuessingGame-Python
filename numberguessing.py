import random

randomNumber = random.randint(1, 100)
attemps = 0

while True:
    try:
        number = int(input('Guess the number between 1 and 100: '))
        attemps += 1

        if (number > randomNumber):
            print('Your number is too High!')
        elif (number < randomNumber):
            print('Your number is too Low!')
        else:
            print(f'Congratulations! You guessed the number in {attemps} attempts.')
            break
    except ValueError:
        print('Please enter a valid number')