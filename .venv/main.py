"""
╔════════════════════════════════════════════╗
║     Программа генерации случайных чисел    ║
╚════════════════════════════════════════════╝

Версия:     0.4.8
Автор:      Дмитрий Подольский
Дата:       2026-09-15
Лицензия:   MIT

Описание:
    Программа разрабатывалась в целях практики при самостоятельном обучении основам Python.

Использование:
    python main.py

Требования:
    - Python 3.14+
"""

import random
import time
from pathlib import Path
import secrets
import os
from datetime import datetime
# from playsound3 import playsound
from colorama import Fore, Back, Style, init

os.system("title loto Randomizer — генератор случайных чисел")

repeat_program = 'y'
while (repeat_program == 'y'):
    init(autoreset=True)
    while True:
        try:
            quantity_of_numbers = int(input(" Сколько чисел сгенерировать: "))
            if (quantity_of_numbers < 1):
                print(Fore.RED + "Ошибка! Число toлжно быть положительным.")
                continue
            break
        except ValueError:
            print(Fore.RED + "Ошибка! Введите целое число")
    while True:
        try:
            begin = int(input("\n От: "))
            if (begin < 1):
                print(Fore.RED + "Ошибка! Число toлжно быть положительным.")
                continue
            break
        except ValueError:
            print(Fore.RED + "Ошибка! Введите целое число")
    while True:
        try:
            to = int(input(" До: "))
            if (to < 2):
                print(Fore.RED + "Ошибка! Число toлжно быть положительным и не меньше 2")
                continue
            break
        except ValueError:
            print(Fore.RED + "Ошибка! Введите целое число")
    while True:
        try:
            circulation_time_generation = input(Fore.BLUE + "\n Сгенерировать время тиража? (y/n): ")
            break
        except ValueError:
            print(Fore.RED + "Ошибка! Введите символ 'y' или 'n'")
    if (circulation_time_generation == 'y'):
        value1 = secrets.randbelow(23)
        value2 = int.from_bytes(os.urandom(8), 'big') % 23
        value3 = random.SystemRandom().randint(8 - 1, 23 - 1)
        hours = (value1 ^ value2 ^ value3) % (23 - 8) + 8

        value1 = secrets.randbelow(59)
        value2 = int.from_bytes(os.urandom(1), 'big') % 59
        value3 = random.SystemRandom().randint(1 - 1, 59 - 1)
        minutes = (value1 ^ value2 ^ value3) % 59 + 1

        print(Fore.GREEN + "\n Приблизительное время тиража:")
        circulation_time = f"{hours:02d}:{minutes:02d}"
        print(" " + circulation_time)
    while True:
        try:
            maximum_interval = int(input(Fore.WHITE + "\n Максимальное время для генерации (в минутах): ")) * 60
            if (maximum_interval < 0):
                print(Fore.RED + "Ошибка! Число toлжно быть не меньше 0")
                continue
            break
        except ValueError:
            print(Fore.RED + "Ошибка! Введите целое число")

    print(Fore.GREEN + "\n Результат:")
    counter = 0
    number_accumulator = []
    hours = 0
    while counter < quantity_of_numbers:
        if maximum_interval > 0:
            one_interval = int(maximum_interval / quantity_of_numbers)
            random_interval = random.randint(1, one_interval)
            time.sleep(random_interval)

        # Генерация с помощью комбинирования системного RNG, os.urandom, secrets и смешивания через XOR
        def generation_number():
            value1 = secrets.randbelow(to)
            value2 = int.from_bytes(os.urandom(begin), 'big') % to
            value3 = random.SystemRandom().randint(begin-1, to-1)
            if begin == 1:
                combined = (value1 ^ value2 ^ value3) % to + begin
            else:
                combined = (value1 ^ value2 ^ value3) % (to - begin) + begin
            return combined

        number_accumulator.append(generation_number())

        # Проверка сгенерированных чисел на совпадения
        if counter > 0:
            secondary_counter = 0
            while secondary_counter < counter:
                if number_accumulator[counter] == number_accumulator[secondary_counter]:
                    number_accumulator[counter] = generation_number()
                    secondary_counter = -1
                secondary_counter += 1

        # playsound('resources/sounds/key.mp3')
        print(number_accumulator[counter], end=" ")
        counter += 1
    print()

    # playsound("resources/sounds/finish.mp3")

    number_accumulator.sort()
    documents = Path.home() / "Documents"
    file_path = documents / "Сгенерированные числа.txt"
    current_date = datetime.now()
    with open(file_path, 'a', encoding='utf-8') as f:
        f.write('Дата: ' + current_date.strftime("%d.%m.%Y | %H:%M:%S"))
        f.write("\n---------------------------")
        f.write('\nРезультат: ')
        for element in number_accumulator:
            f.write(str(element) + " ")
        if circulation_time_generation == 'y':
            f.write("\n---------------------------")
            f.write("\nПриблизительное время тиража — " + circulation_time)
        f.write("\n===========================\n\n")
        f.close()

    repeat_program = input(Fore.BLUE + "\n Сгенерировать ещё раз? (y/n): ")
    print()