"""Tests para pruebas de integración."""
import unittest
from src.game import Game


class TestGameIntegration(unittest.TestCase):
    """Pruebas de integración del juego."""
    
    def setUp(self):
        """Configura el ambiente de prueba."""
        self.game = Game(width=800, height=600, fps=60)
    
    def test_game_initialization(self):
        """Verifica que el juego se inicializa correctamente."""
        self.assertTrue(self.game.running)
        self.assertEqual(self.game.game_state, "playing")
        self.assertIsNotNone(self.game.player)
        self.assertIsNotNone(self.game.enemies)
        self.assertIsNotNone(self.game.dots)
        self.assertIsNotNone(self.game.powerups)
    
    def test_player_creation(self):
        """Verifica que el jugador se crea correctamente."""
        self.assertEqual(self.game.player.x, self.game.width // 2)
        self.assertEqual(self.game.player.y, self.game.height - 100)
    
    def test_enemies_creation(self):
        """Verifica que los enemigos se crean correctamente."""
        self.assertEqual(len(self.game.enemies), 4)
        for enemy in self.game.enemies:
            self.assertTrue(enemy.active)
    
    def test_dots_creation(self):
        """Verifica que los puntos se crean correctamente."""
        self.assertGreater(len(self.game.dots), 0)
        for dot in self.game.dots:
            self.assertFalse(dot.consumed)
    
    def test_powerups_creation(self):
        """Verifica que los Power-Ups se crean correctamente."""
        self.assertEqual(len(self.game.powerups), 2)
        for powerup in self.game.powerups:
            self.assertTrue(powerup.active)
    
    def test_game_restart(self):
        """Verifica que el juego se reinicia correctamente."""
        self.game.score_manager.add_score(100)
        self.game.score_manager.lose_life()
        
        self.game.restart()
        
        self.assertEqual(self.game.game_state, "playing")
        self.assertEqual(self.game.score_manager.get_score(), 0)
        self.assertEqual(self.game.score_manager.get_lives(), 3)
    
    def test_victory_condition(self):
        """Verifica que se detecta la victoria cuando se consumen todos los puntos."""
        # Consumir todos los puntos
        for dot in self.game.dots:
            dot.consume()
        
        initial_state = self.game.game_state
        self.game.update()
        
        self.assertEqual(self.game.game_state, "victory")
    
    def test_game_over_condition(self):
        """Verifica que se detecta el fin de juego cuando se pierden todas las vidas."""
        # Perder todas las vidas
        self.game.score_manager.lose_life()
        self.game.score_manager.lose_life()
        self.game.score_manager.lose_life()
        
        self.game.update()
        
        self.assertEqual(self.game.game_state, "game_over")


if __name__ == '__main__':
    unittest.main()
