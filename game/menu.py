"""
Модуль управления главным меню игры.

RU: Содержит функции для отображения главного меню и обработки выбора пользователя.
FR : Contient les fonctions permettant d'afficher le menu principal et de gérer le choix de l'utilisateur.
EN : Contains functions for displaying the main menu and handling the user's choice.
"""

## 1. Добро  пожаловать
def show_main_menu():
    """
    Отображает главное меню игры.

    RU: Показывает основные действия, доступные игроку.
    FR : Affiche les principales actions disponibles pour le joueur.
    EN : Displays the main actions available to the player.
    """
    print("\n" + "=" * 50)
    print("           🎯 ИГРА «УГАДАЙ ЧИСЛО»")
    print("=" * 50)
    print()
    print("1. 🎮 Новая игра")
    print("2. 📊 Статистика")
    print("3. 📖 Правила игры")
    print("4. 🚪 Выход")
    print("=" * 50)

## 2. Функция выбора пункта меню
def get_menu_choice():
    """
    Получает и проверяет выбор пользователя в главном меню.

    RU: Возвращает число от 1 до 4.
    FR : Retourne un nombre compris entre 1 et 4.
    EN : Returns a number from 1 to 4.
    """
    
    while True:
        choice = input("Ваш выбор: ").strip()
        
        if choice in ("1", "2", "3", "4"):
            return int(choice)
        
        print("⚠️ Ошибка: выберите пункт от 1 до 4.")
