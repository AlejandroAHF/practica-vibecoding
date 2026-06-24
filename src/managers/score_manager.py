"""ScoreManager - Gestor de puntuación."""


class ScoreManager:
    """
    Gestiona el sistema de puntuación.
    
    Attributes:
        score: Puntuación actual
        lives: Vidas actuales
    """
    
    # Valores de puntuación
    POINT_VALUE = 10
    ENEMY_VALUE = 100
    LEVEL_COMPLETE_BONUS = 500
    
    def __init__(self, initial_lives=3):
        """
        Inicializa el gestor de puntuación.
        
        Args:
            initial_lives: Vidas iniciales
        """
        self.score = 0
        self.lives = initial_lives
        self.initial_lives = initial_lives
    
    def add_score(self, points):
        """
        Agrega puntos a la puntuación.
        
        Args:
            points: Puntos a agregar
        """
        self.score += points
    
    def eat_dot(self):
        """Agrega puntos por comer un punto."""
        self.add_score(self.POINT_VALUE)
    
    def eat_enemy(self):
        """Agrega puntos por comer un enemigo."""
        self.add_score(self.ENEMY_VALUE)
    
    def level_completed(self):
        """Agrega bonificación por completar el nivel."""
        self.add_score(self.LEVEL_COMPLETE_BONUS)
    
    def lose_life(self):
        """Resta una vida."""
        self.lives -= 1
    
    def reset(self):
        """Reinicia el gestor de puntuación."""
        self.score = 0
        self.lives = self.initial_lives
    
    def get_score(self):
        """Retorna la puntuación actual."""
        return self.score
    
    def get_lives(self):
        """Retorna las vidas actuales."""
        return self.lives
    
    def is_game_over(self):
        """Verifica si el juego ha terminado."""
        return self.lives <= 0
    
    def __str__(self):
        """Representación en texto."""
        return f"Score: {self.score} | Lives: {self.lives}"
