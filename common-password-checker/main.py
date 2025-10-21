def check_password(password: str):
    with open('passwords.txt', 'r') as file:
        common_passwords: list[str] = file.read().splitlines()

    for i, common_password in enumerate(common_passwords, start=1):
        if password == common_password:
            print(f'{password} is a common password. (#{i})')
            return

    print(f'{password} is unique')

def main():
    user_password: str = input('Enter a password (at least 8 characters): ')
    if len(user_password) < 8:
        print('Password must be at least 8 characters')
        return
    else:
        check_password(user_password)

if __name__ == '__main__':
    main()