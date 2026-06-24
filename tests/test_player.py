"""Tests para la clase Player."""
import unittest
from src.entities.player import Player
from src.managers.score_manager import ScoreManager


class TestPlayer(unittest.TestCase):
    """Pruebas unitarias para la clase Player."""
    
    def setUp(self):
        """Configura el ambiente de prueba."""
        self.player = Player(100, 100, speed=5)
        self.score_manager = ScoreManager()
    
    def test_player_initialization(self):
        """Verifica que el jugador se inicializa correctamente."""
        self.assertEqual(self.player.x, 100)
        self.assertEqual(self.player.y, 100)
        self.assertEqual(self.player.speed, 5)
        self.assertFalse(self.player.is_powered)
    
    def test_player_direction(self):
        """Verifica que la dirección se actualiza correctamente."""
        self.assertEqual(self.player.direction, (0, 0))
        self.assertEqual(self.player.next_direction, (0, 0))
    
    def test_player_activate_powerup(self):
        """Verifica que el Power-Up se activa correctamente."""
        self.assertFalse(self.player.is_powered)
        self.player.activate_powerup()
        self.assertTrue(self.player.is_powered)
        self.assertEqual(self.player.power_timer, 600)
    
    def test_player_deactivate_powerup(self):
        """Verifica que el Power-Up se desactiva correctamente."""
        self.player.activate_powerup()
        self.assertTrue(self.player.is_powered)
        self.player.deactivate_powerup()
        self.assertFalse(self.player.is_powered)
        self.assertEqual(self.player.power_timer, 0)
    
    def test_player_eat_dot(self):
        """Verifica que el jugador consume puntos correctamente."""
        initial_score = self.score_manager.get_score()
        self.player.eat_dot(self.score_manager)
        self.assertEqual(self.score_manager.get_score(), initial_score + 10)
    
    def test_player_eat_enemy_without_powerup(self):
        """Verifica que el jugador no consume enemigos sin Power-Up."""
        initial_score = self.score_manager.get_score()
        self.player.eat_enemy(self.score_manager)
        self.assertEqual(self.score_manager.get_score(), initial_score)
    
    def test_player_eat_enemy_with_powerup(self):
        """Verifica que el jugador consume enemigos con Power-Up."""
        self.player.activate_powerup()
        initial_score = self.score_manager.get_score()
        self.player.eat_enemy(self.score_manager)
        self.assertEqual(self.score_manager.get_score(), initial_score + 100)
    
    def test_player_respawn(self):
        """Verifica que el jugador reaparece en la posición inicial."""
        original_x = self.player.x
        original_y = self.player.y
        
        self.player.x = 300
        self.player.y = 300
        self.player.activate_powerup()
        
        self.player.respawn()
        
        self.assertEqual(self.player.x, original_x)
        self.assertEqual(self.player.y, original_y)
        self.assertFalse(self.player.is_powered)
    
    def test_player_get_rect(self):
        """Verifica que se obtiene el rectángulo de colisión."""
        rect = self.player.get_rect()
        self.assertEqual(rect.centerx, 100)
        self.assertEqual(rect.centery, 100)


if __name__ == '__main__':
    unittest.main()
