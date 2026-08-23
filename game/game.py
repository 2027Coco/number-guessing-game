"""
Игровая логика проекта «Угадай число».

RU: Содержит функции, отвечающие непосредственно за игровой процесс.
FR : Contient les fonctions responsables du déroulement du jeu.
EN : Contains functions responsible for the game process.
"""

import random

# Валидация элемента, введенного пользователя
def get_valid_guess(min_number, max_number):
    """
    Получает и проверяет число, введённое пользователем.

    RU: Проверяем, что пользователь ввёл целое число в допустимом диапазоне.
    FR : Vérifie que l'utilisateur a saisi un nombre entier dans la plage autorisée.
    EN : Checks that the user entered an integer within the allowed range.
    """
    
    # Повторять проверку до тех пор, пока мы не получим корректное значение.
    while True:
        user_input = input(
            f"Введите число от {min_number} до {max_number}: "
        )
        
        # «Попробуй преобразовать ввод в int. Если Python получил ValueError,
        # не падай — покажи пользователю сообщение и попроси ввод ещё раз».
        try:
            guess = int(user_input)
        except ValueError:
            print("⚠️ Ошибка: необходимо ввести целое число.")
            print()
            continue
        
        if guess < min_number or guess > max_number:
            print(
                f"⚠️ Ошибка: число должно находиться "
                f"в диапазоне от {min_number} до {max_number}."
            )
            print()
            continue
        
        return guess

# Начнем играть
def start_game(settings):
    """
    Запускает основную игру.
    
    RU: Здесь будет находиться основная игровая логика.
    FR : La logique principale du jeu sera placée ici.
    EN : The main game logic will be placed here.
    
    RU: Игрок получает 10 попыток, чтобы угадать число.
    FR : Le joueur dispose de 10 tentatives pour deviner le nombre.
    EN : The player has 10 attempts to guess the number.
    """
    min_number = settings["min_number"]
    max_number = settings["max_number"]
    max_attempts = settings["max_attempts"]
    
    secret_number = random.randint(min_number, max_number)
    
    print(f"Я загадал число от {min_number} до {max_number}.")
    print(f"У вас есть {max_attempts} попыток.")
    print()
    
    for attempt in range(1, max_attempts + 1):
        print(f"Попытка {attempt} из {max_attempts}")
        
        guess = get_valid_guess(min_number, max_number)
        
        # return возвращает не просто завершение функции, а словарь с результатом.
        if guess == secret_number:
            print("🎉 Поздравляю! Вы угадали число!")
            print(f"Вы угадали с {attempt}-й попытки.")
            return {
                "won": True,
                "attempts": attempt,
                "difficulty": settings["name"]
            }
        elif guess < secret_number:
            print("Моё число больше.")
        else:
            print("Моё число меньше.")
        
        remaining_attempts = max_attempts - attempt
        print(f"Осталось попыток: {remaining_attempts}")
        print()
    
    print("❌ Попытки закончились!")
    print(f"Загаданное число было: {secret_number}")
    return {
        "won": False,
        "attempts": max_attempts,
        "difficulty": settings["name"]
    }
