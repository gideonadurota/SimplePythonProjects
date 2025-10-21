import itertools
import string
import time
from string import ascii_lowercase


def common_guess(word: str) -> str | None:
    with open('words.txt', 'r') as file:
        word_list: list[str] = file.read().splitlines()

    for i, match in enumerate(word_list, start=1):
        if match == word:
            return f'Common match: {match} (#{i})'

def brute_force(word: str, length: int, digits: bool = False, symbols: bool = False) -> str:
    chars: str = ascii_lowercase

    if digits:
        chars += string.digits

    if symbols:
        chars += string.punctuation

    attempts: int = 0

    # itertools.product goes through each character and combines in such a way like aaaa, aaab, aaac and so on. Perfect for brute forcing.
    for guess in itertools.product(chars, repeat=length):
        attempts += 1
        guess = ''.join(guess)

        if guess == word:
            return f'"{word}" was cracked in #{attempts} attempts"'

        # print(guess, attempts)

def main():
    password: str = input('Enter a password: ')
    length: int = len(password)
    use_digits: bool = False
    use_symbols: bool = False

    for char in password:
        if char in string.digits:
            use_digits = True
        if char in string.punctuation:
            use_symbols = True

    print("searching...")
    # password: str = 'xbc1'

    start_time: float = time.perf_counter()

    if common_match := common_guess(password):
        print(common_match)
    else:
        if cracked := brute_force(password, length=length, digits=use_digits, symbols=use_symbols):
            print(cracked)
        else:
            print('There was no match')
    end_time: float = time.perf_counter()
    print(round(end_time - start_time, 2),'s')

if __name__ == '__main__':
    main()