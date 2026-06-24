"""Tests para la clase ScoreManager."""
import unittest
from src.managers.score_manager import ScoreManager


class TestScoreManager(unittest.TestCase):
    """Pruebas unitarias para la clase ScoreManager."""
    
    def setUp(self):
        """Configura el ambiente de prueba."""
        self.score_manager = ScoreManager(initial_lives=3)
    
    def test_initialization(self):
        """Verifica la inicialización del gestor de puntuación."""
        self.assertEqual(self.score_manager.get_score(), 0)
        self.assertEqual(self.score_manager.get_lives(), 3)
        self.assertFalse(self.score_manager.is_game_over())
    
    def test_add_score(self):
        """Verifica que se pueden agregar puntos."""
        self.score_manager.add_score(50)
        self.assertEqual(self.score_manager.get_score(), 50)
        
        self.score_manager.add_score(30)
        self.assertEqual(self.score_manager.get_score(), 80)
    
    def test_eat_dot(self):
        """Verifica que se agregan puntos al comer un punto."""
        initial_score = self.score_manager.get_score()
        self.score_manager.eat_dot()
        self.assertEqual(self.score_manager.get_score(), initial_score + 10)
    
    def test_eat_enemy(self):
        """Verifica que se agregan puntos al comer un enemigo."""
        initial_score = self.score_manager.get_score()
        self.score_manager.eat_enemy()
        self.assertEqual(self.score_manager.get_score(), initial_score + 100)
    
    def test_level_completed(self):
        """Verifica que se agrega bonificación al completar nivel."""
        initial_score = self.score_manager.get_score()
        self.score_manager.level_completed()
        self.assertEqual(self.score_manager.get_score(), initial_score + 500)
    
    def test_lose_life(self):
        """Verifica que se resta una vida."""
        self.assertEqual(self.score_manager.get_lives(), 3)
        self.score_manager.lose_life()
        self.assertEqual(self.score_manager.get_lives(), 2)
        self.score_manager.lose_life()
        self.assertEqual(self.score_manager.get_lives(), 1)
        self.score_manager.lose_life()
        self.assertEqual(self.score_manager.get_lives(), 0)
    
    def test_game_over(self):
        """Verifica que el juego termina cuando se pierden todas las vidas."""
        self.assertFalse(self.score_manager.is_game_over())
        
        self.score_manager.lose_life()
        self.score_manager.lose_life()
        self.score_manager.lose_life()
        
        self.assertTrue(self.score_manager.is_game_over())
    
    def test_reset(self):
        """Verifica que el gestor se reinicia correctamente."""
        self.score_manager.add_score(100)
        self.score_manager.lose_life()
        self.score_manager.lose_life()
        
        self.score_manager.reset()
        
        self.assertEqual(self.score_manager.get_score(), 0)
        self.assertEqual(self.score_manager.get_lives(), 3)
        self.assertFalse(self.score_manager.is_game_over())
    
    def test_score_values_constants(self):
        """Verifica que los valores de puntuación son correctos."""
        self.assertEqual(ScoreManager.POINT_VALUE, 10)
        self.assertEqual(ScoreManager.ENEMY_VALUE, 100)
        self.assertEqual(ScoreManager.LEVEL_COMPLETE_BONUS, 500)


if __name__ == '__main__':
    unittest.main()
