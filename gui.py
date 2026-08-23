"""
Графический интерфейс проекта «Угадай число».

RU: Содержит функции, отвечающие за графический интерфейс игры.
FR : Contient les fonctions responsables de l'interface graphique du jeu.
EN : Contains functions responsible for the graphical interface of the game.
"""

# Подключаем Tkinter.
import tkinter as tk

# Общие настройки интерфейса

WINDOW_BG = "#f4f6f8"

BUTTON_BG = "#ffffff"
BUTTON_ACTIVE_BG = "#e6f1ff"
ENTRY_BG = "#ffffff"
TEXT_COLOR = "#222222"

TITLE_FONT = ("Arial", 20, "bold")
WINDOW_TITLE_FONT = ("Arial", 18, "bold")
SUBTITLE_FONT = ("Arial", 11)
BUTTON_FONT = ("Arial", 11)
TEXT_FONT = ("Arial", 11)
WINDOW_TEXT_FONT = ("Arial", 11)

# Подключаем Random
import random

# Импортируем функцию выбора уровня сложности
from game.difficulty import DIFFICULTY_LEVELS

# Импортируем фунцию запуска игры

# Импортируем функцию показа правил

# Импортируем функции работы со статистикой
from game.game_statistics import (
    load_statistics,
    save_statistics,
    update_statistics
)

# Обработчики кнопок
## 1. Выход из приложения
def exit_application(window):
    """
    Закрывает приложение.

    RU: Завершает работу графического интерфейса.
    FR : Ferme l'application graphique.
    EN : Closes the graphical application.
    """
    
    window.destroy()

## 2. Окно показа правил
def show_rules_window(window):
    """
    Открывает окно с правилами игры.

    RU: Отображает правила игры в отдельном окне.
    FR : Affiche les règles du jeu dans une fenêtre séparée.
    EN : Displays the game rules in a separate window.
    """
    
    rules_window = tk.Toplevel(window)
    
    rules_window.title("Правила игры")
    rules_window.geometry("600x650")
    rules_window.resizable(False, False)
    rules_window.configure(bg=WINDOW_BG)
    
    title_label = tk.Label(
        rules_window,
        text="📖 ПРАВИЛА ИГРЫ",
        font=WINDOW_TITLE_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    title_label.pack(pady=20)
    
    rules_text = tk.Label(
        rules_window,
        text=(
            "Компьютер загадывает случайное число.\n\n"
            "Ваша задача — угадать это число\n"
            "за ограниченное количество попыток.\n\n"
            "После каждой попытки компьютер сообщает:\n\n"
            "• Моё число больше.\n"
            "• Моё число меньше.\n"
            "• Вы угадали число!\n\n"
            "У игры есть три уровня сложности:\n\n"
            "1. Лёгкий — числа от 1 до 50, 10 попыток\n"
            "2. Средний — числа от 1 до 100, 10 попыток\n"
            "3. Сложный — числа от 1 до 500, 20 попыток\n\n"
            "Неверный ввод или число вне диапазона\n"
            "не засчитываются как попытка.\n\n"
            "После каждой игры результат сохраняется\n"
            "в файл statistics.json."
        ),
        font=WINDOW_TEXT_FONT,
        justify="left",
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    rules_text.pack(padx=30, pady=10)
    
    close_button = tk.Button(
        rules_window,
        text="Закрыть",
        width=20,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=rules_window.destroy
    )
    close_button.pack(pady=20)

## 3. Окно показа статистики
def show_statistics_window():
    """
    Открывает окно статистики.

    RU: Отображает статистику текущей игровой сессии.
    FR : Affiche les statistiques de la session de jeu actuelle.
    EN : Displays the statistics of the current game session.
    """
    
    statistics = load_statistics()
    
    statistics_window = tk.Toplevel()
    statistics_window.configure(bg=WINDOW_BG)
    
    statistics_window.title("Статистика")
    statistics_window.geometry("500x400")
    
    title_label = tk.Label(
        statistics_window,
        text="📊 СТАТИСТИКА",
        font=WINDOW_TITLE_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    title_label.pack(pady=25)
    
    games_played = statistics["games_played"]
    wins = statistics["wins"]
    losses = statistics["losses"]
    
    if games_played > 0:
        win_rate = wins / games_played * 100
        average_attempts = sum(statistics["attempts"]) / games_played
        best_attempts = statistics["best_attempts"]
    else:
        win_rate = 0
        average_attempts = 0
        best_attempts = 0
    
    statistics_text = tk.Label(
        statistics_window,
        text=(
            f"Игр сыграно:       {games_played}\n"
            f"Побед:             {wins}\n"
            f"Поражений:         {losses}\n"
            f"Процент побед:     {win_rate:.1f}%\n"
            f"Среднее попыток:   {average_attempts:.1f}\n"
            f"Лучшая игра:       {best_attempts} попытки"
        ),
        font=WINDOW_TEXT_FONT,
        justify="left",
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    statistics_text.pack(pady=20)
    
    close_button = tk.Button(
        statistics_window,
        text="Закрыть",
        width=20,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=statistics_window.destroy
    )
    close_button.pack(pady=20)

## 4. Запуск новой игры
def start_new_game(settings, difficulty_window):
    """
    Запускает новую игру выбранного уровня сложности.

    RU: Закрывает окно выбора сложности и запускает игровой процесс.
    FR : Ferme la fenêtre de sélection et démarre la partie.
    EN : Closes the difficulty selection window and starts the game.
    """
    
    difficulty_window.destroy()
    
    game_window = tk.Toplevel()
    
    game_window.title("Игра")
    game_window.geometry("600x500")
    game_window.resizable(False, False)
    
    game_window.protocol(
        "WM_DELETE_WINDOW",
        game_window.destroy
    )
    
    # Загаданное число
    secret_number = random.randint(
        settings["min_number"],
        settings["max_number"]
    )
    
    # Счётчик попыток
    attempts = 0
    
    # Загрузка статистики
    statistics = load_statistics()
    
    title_label = tk.Label(
        game_window,
        text="🎯 ИГРА «УГАДАЙ ЧИСЛО»",
        font=WINDOW_TITLE_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    title_label.pack(pady=25)
    
    info_label = tk.Label(
        game_window,
        text=(
            f"Уровень: {settings['name']}\n"
            f"Числа от {settings['min_number']} "
            f"до {settings['max_number']}\n"
            f"Попыток: {settings['max_attempts']}"
        ),
        font=WINDOW_TEXT_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    info_label.pack(pady=10)
    
    instruction_label = tk.Label(
        game_window,
        text="Введите ваше число: ",
        font=WINDOW_TEXT_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    instruction_label.pack(pady=10)
    
    guess_entry = tk.Entry(
        game_window,
        width=20,
        font=("Arial", 14),
        justify="center",
        bg=ENTRY_BG,
        fg=TEXT_COLOR
    )
    guess_entry.pack(pady=10)
    
    message_label = tk.Label(
        game_window,
        text="",
        font=WINDOW_TEXT_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR,
        justify="center"
    )
    message_label.pack(pady=15)
    
    attempts_label = tk.Label(
        game_window,
        text=f"Попытка: 0 из {settings['max_attempts']}",
        font=WINDOW_TEXT_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    attempts_label.pack(pady=5)
    
    # Проверка догадки
    def check_guess():
        nonlocal attempts
        
        value = guess_entry.get()
        
        guess_entry.delete(0, tk.END)
        
        try:
            guess = int(value)
        except ValueError:
            message_label.config(
                text="⚠️ Ошибка: необходимо ввести целое число."
            )
            guess_entry.focus()
            return
        
        if not (
            settings["min_number"]
            <= guess
            <= settings["max_number"]
        ):
            message_label.config(
                text=(
                    f"⚠️ Введите число от "
                    f"{settings['min_number']} до "
                    f"{settings['max_number']}."
                )
            )
            return
        
        attempts += 1
        
        attempts_label.config(
            text=(
                f"Попытка: {attempts} "
                f"из {settings['max_attempts']}"
            )
        )
        
        if guess == secret_number:
            message_label.config(
                text=(
                    "🎉 Поздравляю! Вы угадали число!\n"
                    f"Попыток: {attempts}"
                )
            )
            
            game_result = {
                "won": True,
                "attempts": attempts
            }
            
            update_statistics(statistics, game_result)
            save_statistics(statistics)
            
            check_button.config(state="disabled")
            
            new_game_button.config(
                state="normal",
                command=lambda: (
                    game_window.destroy(),
                    show_difficulty_window()
                )
            )
        
        elif guess < secret_number:
            message_label.config(
                text="Моё число больше."
            )
        
        else:
            message_label.config(
                text="Моё число меньше."
            )
        
        if attempts >= settings["max_attempts"] and guess != secret_number:
            message_label.config(
                text=(
                    "😔 Попытки закончились.\n"
                    f"Загаданное число: {secret_number}"
                )
            )
            
            game_result = {
                "won": False,
                "attempts": attempts
            }

            update_statistics(statistics, game_result)
            save_statistics(statistics)
            
            check_button.config(state="disabled")
            
            new_game_button.config(
                state="normal",
                command=lambda: (
                    game_window.destroy(),
                    show_difficulty_window()
                )
            )
        
        guess_entry.delete(0, tk.END)
        guess_entry.focus()
    
    check_button = tk.Button(
        game_window,
        text="Проверить",
        width=20,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=check_guess
    )
    check_button.pack(pady=15)
    
    game_window.bind(
        "<Return>",
        lambda event: check_guess()
    )
    
    new_game_button = tk.Button(
        game_window,
        text="🎮 Новая игра",
        width=20,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        state="disabled"
    )
    new_game_button.pack(pady=5)
    
    close_button = tk.Button(
        game_window,
        text="Выйти из игры",
        width=20,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=game_window.destroy
    )
    close_button.pack(pady=10)

## 5. Окно показа уровня сложности игры
def show_difficulty_window():
    """
    Открывает окно выбора уровня сложности.

    RU: Позволяет пользователю выбрать уровень сложности игры.
    FR : Permet à l'utilisateur de choisir le niveau de difficulté.
    EN : Allows the user to choose the game difficulty level.
    """
    
    difficulty_window = tk.Toplevel()
    
    difficulty_window.title("Новая игра")
    difficulty_window.geometry("500x450")
    difficulty_window.configure(bg=WINDOW_BG)

    title_label = tk.Label(
        difficulty_window,
        text="🎮 НОВАЯ ИГРА",
        font=TITLE_FONT,
        bg=WINDOW_BG
    )
    title_label.pack(pady=25)
    
    instruction_label = tk.Label(
        difficulty_window,
        text="Выберите уровень сложности:",
        font=TEXT_FONT,
        bg=WINDOW_BG
    )
    instruction_label.pack(pady=10)
    
    easy_button = tk.Button(
        difficulty_window,
        text="🟢 Лёгкий",
        width=25,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=lambda: start_new_game(
            DIFFICULTY_LEVELS["1"],
            difficulty_window
        )
    )
    easy_button.pack(pady=8)
    
    medium_button = tk.Button(
        difficulty_window,
        text="🟡 Средний",
        width=25,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=lambda: start_new_game(
            DIFFICULTY_LEVELS["2"],
            difficulty_window
        )
    )
    medium_button.pack(pady=8)

    hard_button = tk.Button(
        difficulty_window,
        text="🔴 Сложный",
        width=25,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=lambda: start_new_game(
            DIFFICULTY_LEVELS["3"],
            difficulty_window
        )
    )
    hard_button.pack(pady=8)
    
    cancel_button = tk.Button(
        difficulty_window,
        text="Отмена",
        width=20,
        font=BUTTON_FONT,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=difficulty_window.destroy
    )
    cancel_button.pack(pady=25)

# Создание главного окна
def create_main_window():
    """
    Создаёт главное окно приложения.

    RU: Создаёт и настраивает базовое окно Tkinter.
    FR : Crée et configure la fenêtre principale de Tkinter.
    EN : Creates and configures the main Tkinter window.
    """
    
    # Создаём главное окно.
    window = tk.Tk()
    
    window.title("Игра «Угадай число»")
    window.geometry("600x400")
    window.configure(bg=WINDOW_BG)
    
    # Заголовок игры
    title_label = tk.Label(
        window,
        text="🎯 ИГРА «УГАДАЙ ЧИСЛО»",
        font=TITLE_FONT,
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    title_label.pack(pady=30)
    
    # Подзаголовок игры
    subtitle_label = tk.Label(
        window,
        text=(
            "Угадайте число, загаданное компьютером.\n"
            "Выберите уровень сложности и начните игру!"
        ),
        font=SUBTITLE_FONT,
        justify="center",
        bg=WINDOW_BG,
        fg=TEXT_COLOR
    )
    subtitle_label.pack(pady=5)
    
    # Кнопка новой игры
    new_game_button = tk.Button(
        window,
        text="🎮 Новая игра",
        font=BUTTON_FONT,
        width=25,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=show_difficulty_window
    )
    new_game_button.pack(pady=8)
    
    # Кнопка статистики
    statistics_button = tk.Button(
        window,
        text="📊 Статистика",
        font=BUTTON_FONT,
        width=25,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=show_statistics_window
    )
    statistics_button.pack(pady=8)
    
    # Кнопка правил
    rules_button = tk.Button(
        window,
        text="📖 Правила игры",
        font=BUTTON_FONT,
        width=25,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=lambda: show_rules_window(window)
    )
    rules_button.pack(pady=8)
    
    # Кнопка выхода
    exit_button = tk.Button(
        window,
        text="🚪 Выход",
        font=BUTTON_FONT,
        width=25,
        bg=BUTTON_BG,
        fg=TEXT_COLOR,
        activebackground=BUTTON_ACTIVE_BG,
        command=lambda: exit_application(window) # означает: «Когда пользователь нажмёт кнопку, вызови exit_application(window)».
    )
    exit_button.pack(pady=8)
    
    return window
