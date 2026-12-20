import random

# Generate a random integer between 1 and 100
secret_number = random.randint(1, 100)

prompt = ('\n\tEnter a random number: ')

while True:
    number = input(prompt)
    number = int(number)
    
    if number > secret_number:
        print('Too High!, Try again.')
    elif number < secret_number:
        print('Too Low!, Try again.')
    elif number == secret_number:
        print('----- Correct!, You win!! -----')
        break
