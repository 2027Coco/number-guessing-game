"""
Модуль управления статистикой игры.

RU: Содержит функции для создания, загрузки, сохранения и обновления статистики игровых сессий.
FR : Contient les fonctions permettant de créer, charger, sauvegarder et mettre à jour les statistiques des sessions de jeu.
EN : Contains functions for creating, loading, saving, and updating game session statistics.
"""

# Импортируем json
# Для нашей игры JSON — отличный вариант.
import json

# Статистика игрока/пользователя
def create_statistics():
    """
    Создаёт начальную статистику игровой сессии.

    RU: Все показатели начинаются с нуля.
    FR : Tous les indicateurs commencent à zéro.
    EN : All statistics start at zero.
    """
    
    return {
        "games_played": 0,
        "wins": 0,
        "losses": 0,
        "attempts": [],
        "best_attempts": None
    }

# Функция сохранения
def save_statistics(statistics):
    """
    Сохраняет статистику игровой сессии в JSON-файл.

    RU: Сохраняет текущую статистику на диске.
    FR : Enregistre les statistiques actuelles sur le disque.
    EN : Saves the current statistics to disk.
    """
    with open("statistics.json", "w", encoding="utf-8") as file:
        # dump - превращает Python-словарь в JSON.
        # Почему: ensure_ascii=False?
        # Без этого Python может записать кириллицу в виде специальных Unicode-последовательностей.
        # Благодаря нему русский текст сохраняется нормально.
        # А indent=4 делает JSON красивым.
        
        json.dump(
            statistics,
            file,
            ensure_ascii=False,
            indent=4
        )

# Функция загрузки
def load_statistics():
    """
    Загружает статистику из JSON-файла.

    RU: Если файл существует, возвращает сохранённую статистику.
    FR : Si le fichier existe, retourne les statistiques sauvegardées.
    EN : If the file exists, returns the saved statistics.
    """
    try:
        with open("statistics.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return create_statistics()

# Функция обновления статистики
def update_statistics(statistics, game_result):
    """
    Обновляет статистику после завершения игры.

    RU: Добавляет результат текущей партии в общую статистику.
    FR : Ajoute le résultat de la partie actuelle aux statistiques générales.
    EN : Adds the current game result to the overall statistics.
    """
    statistics["games_played"] += 1
    statistics["attempts"].append(game_result["attempts"])
    
    if game_result["won"]:
        statistics["wins"] += 1
    else:
        statistics["losses"] += 1
    
    # Нужно потому, что в начале у нас нет никакого лучшего результата.
    if (
        statistics["best_attempts"] is None
        or game_result["attempts"] < statistics["best_attempts"]
    ):
        statistics["best_attempts"] = game_result["attempts"]

# Отображение статистики
def display_statistics(statistics):
    """
    Отображает статистику игровой сессии.

    RU: Показываем количество игр, побед, поражений и лучшие результаты.
    FR : Affiche le nombre de parties, victoires, défaites et meilleurs résultats.
    EN : Displays games played, wins, losses, and best results.
    """
    games_played = statistics["games_played"]
    wins = statistics["wins"]
    losses = statistics["losses"]
    
    if games_played > 0:
        win_rate = wins / games_played * 100
        average_attempts = (
            sum(statistics["attempts"]) / games_played
        )
    else:
        win_rate = 0
        average_attempts = 0
    
    print()
    print("=" * 50)
    print("           СТАТИСТИКА СЕССИИ")
    print("=" * 50)
    print(f"Игр сыграно:       {games_played}")
    print(f"Побед:             {wins}")
    print(f"Поражений:         {losses}")
    print(f"Процент побед:     {win_rate:.1f}%")
    print(f"Среднее попыток:   {average_attempts:.1f}")
    print(f"Лучшая игра:       {statistics['best_attempts']} попытки")
    print("=" * 50)

