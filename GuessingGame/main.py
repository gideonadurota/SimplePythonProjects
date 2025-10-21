from random import randint

lower_num, higher_num = 1, 10
random_number: int = randint(lower_num, higher_num)
print(f"Guess the number in the range between {lower_num} and {higher_num}. You have 3 tries")

tries: int = 0

while tries < 3:
    try:
        user_guess: int = int(input("Guess: "))
    except ValueError as e:
        print("Please enter a valid number.")
        continue

    if user_guess > random_number:
        print('The number is lower than the guess.')
        tries += 1
        if tries == 3:
            print(f"You have exhausted your {tries} tries.")
    elif user_guess < random_number:
        print('The number is higher than the guess.')
        tries += 1
        if tries == 3:
            print(f"You have exhausted your {tries} tries.")
    else:
        print(f'You guessed it correctly in {tries+1} tries.!')
        break