"""main.py - Punto de entrada del juego."""
from src.game import Game


def main():
    """Función principal para ejecutar el juego."""
    game = Game(width=800, height=600, fps=60)
    game.run()


if __name__ == "__main__":
    main()
