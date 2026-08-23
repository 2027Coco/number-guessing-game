# Импортируем функцию создания графического интерфейса пользователя (GUI)
from gui import create_main_window

# Главная функция программы
def main():
    """
    Главная функция программы.

    RU: Управляет всей игровой сессией.
    FR : Contrôle toute la session de jeu.
    EN : Controls the entire game session.
    """
    
    window = create_main_window()
    window.mainloop()

if __name__ == "__main__":
    main()