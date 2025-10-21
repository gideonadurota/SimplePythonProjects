import random

def roll_dice(amount: int = 2) -> list[int]:
    if amount < 1:
        raise ValueError('Amount must be greater than 0.')

    rolls: list[int] = []
    for i in range(amount):
        random_roll: int = random.randint(1, 6)
        rolls.append(random_roll)

    return rolls

def roll_sum(rolls: list[int]) -> int:
    return sum(rolls)

def main():
    while True:
        try:
            user_input: str = input('How many dice will you like to roll? ')

            if user_input.lower() == 'quit':
                print('Thanks for playing the game')
                break

            rolls = roll_dice(int(user_input))
            print(*rolls, sep=', ')
            print(f'The sum of the dice rolls is {roll_sum(rolls)}')
        except ValueError as e:
            print("Invalid input. Try again.")

if __name__ == '__main__':
    main()