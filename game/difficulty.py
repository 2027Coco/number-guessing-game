"""
Модуль управления уровнями сложности игры.

RU: Содержит настройки всех уровней сложности.
FR : Contient les paramètres de tous les niveaux de difficulté.
EN : Contains the settings for all difficulty levels.
"""

# Настройки уровней сложности
# RU: Каждый уровень содержит диапазон чисел и количество попыток.
# FR : Chaque niveau contient une plage de nombres et un nombre d'essais.
# EN : Each level contains a number range and a number of attempts.

# Уровни сложности: словраь словарей
# Это очень полезная концепция: данные отделены от логики.
# Позже, если я захочу изменить сложный уровень с 1–500 на 1–1000,
# мне не придётся искать десяток if по программе. Я просто изменю настройку здесь.
DIFFICULTY_LEVELS = {
    "1": {
        "name": "Лёгкий",
        "min_number": 1,
        "max_number": 50,
        "max_attempts": 10
    },
    "2": {
        "name": "Средний",
        "min_number": 1,
        "max_number": 100,
        "max_attempts": 10
    },
    "3": {
            "name": "Сложный",
            "min_number": 1,
            "max_number": 500,
            "max_attempts": 20
        }
}

# Функция определения уровня сложности
def choose_difficulty():
    """
    Выбор уровня сложности.

    RU: Показывает пользователю доступные уровни и
    возвращает настройки выбранного уровня.

    FR : Affiche les niveaux disponibles et
    retourne les paramètres du niveau sélectionné.

    EN : Displays available difficulty levels and
    returns the settings of the selected level.
    """
    print("Выберите уровень сложности:")
    print()
    
    for level, settings in DIFFICULTY_LEVELS.items():
        print(
            f"{level}. {settings['name']} — "
            f"числа от {settings['min_number']} до {settings['max_number']}, "
            f"{settings['max_attempts']} попыток"
        )
    
    print()
    
    while True:
        try:
            choice = input("Ваш выбор: ")
            
            if choice not in DIFFICULTY_LEVELS:
                print("⚠️ Ошибка: выберите уровень 1, 2 или 3.")
                continue
            
            return DIFFICULTY_LEVELS[choice]
        
        except ValueError:
            print("⚠️ Ошибка: выберите уровень 1, 2 или 3.")
            print()
