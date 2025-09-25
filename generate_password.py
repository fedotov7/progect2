import random
import string
-*- coding: utf-8 -*-

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

if __name__ == "__main__":
    try:
        password_length = int(input("Введите желаемую длину пароля (например, 15): "))
        if password_length <= 0:
            print("Длина пароля должна быть положительным числом.")
        else:
            new_password = generate_password(password_length)
            print(f"Ваш сгенерированный пароль: {new_password}")
    except ValueError:
        print("Пожалуйста, введите корректное число для длины пароля.")
