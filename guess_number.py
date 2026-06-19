# Первый проект. Игра "Угадай число"
import random

random_number = random.randint(1,100)
print("Я загадал число от 1 до 100")

user_number = int(input("Попробуй угадать число: "))

while True:
    if user_number == random_number:
        print("Молодец!Ты угадал!")
        break
    elif user_number == 0:
        print("На 0 делить нельзя!")
        user_number = int(input("Введи другое число чмо:"))
        continue
    else:
        if random_number > user_number:
            new = random_number / user_number
            print("Загаданное число больше твоего числа в",round(new,1), 'раза')
        else:
            new = user_number / random_number
            print("Загаданное число меньше твоего число в",round(new,1), 'раза')
        user_number = int(input("Попробуй еще раз: "))