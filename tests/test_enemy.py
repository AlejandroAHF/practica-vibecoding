"""Tests para la clase Enemy."""
import unittest
from src.entities.enemy import Enemy
from src.entities.player import Player


class TestEnemy(unittest.TestCase):
    """Pruebas unitarias para la clase Enemy."""
    
    def setUp(self):
        """Configura el ambiente de prueba."""
        self.enemy = Enemy(100, 100, speed=3)
        self.player = Player(200, 200)
    
    def test_enemy_initialization(self):
        """Verifica que el enemigo se inicializa correctamente."""
        self.assertEqual(self.enemy.x, 100)
        self.assertEqual(self.enemy.y, 100)
        self.assertEqual(self.enemy.speed, 3)
        self.assertFalse(self.enemy.vulnerable)
        self.assertTrue(self.enemy.active)
    
    def test_enemy_make_vulnerable(self):
        """Verifica que el enemigo se vuelve vulnerable."""
        self.assertFalse(self.enemy.vulnerable)
        self.enemy.make_vulnerable()
        self.assertTrue(self.enemy.vulnerable)
    
    def test_enemy_make_safe(self):
        """Verifica que el enemigo se vuelve seguro."""
        self.enemy.make_vulnerable()
        self.assertTrue(self.enemy.vulnerable)
        self.enemy.make_safe()
        self.assertFalse(self.enemy.vulnerable)
    
    def test_enemy_be_eaten_when_vulnerable(self):
        """Verifica que el enemigo es comido cuando es vulnerable."""
        self.enemy.make_vulnerable()
        result = self.enemy.be_eaten()
        self.assertTrue(result)
        self.assertFalse(self.enemy.active)
    
    def test_enemy_be_eaten_when_safe(self):
        """Verifica que el enemigo no es comido cuando es seguro."""
        result = self.enemy.be_eaten()
        self.assertFalse(result)
        self.assertTrue(self.enemy.active)
    
    def test_enemy_respawn(self):
        """Verifica que el enemigo reaparece correctamente."""
        original_x = self.enemy.x
        original_y = self.enemy.y
        
        self.enemy.active = False
        self.enemy.x = 300
        self.enemy.y = 300
        
        self.enemy.respawn()
        
        self.assertEqual(self.enemy.x, original_x)
        self.assertEqual(self.enemy.y, original_y)
        self.assertTrue(self.enemy.active)
    
    def test_enemy_get_rect(self):
        """Verifica que se obtiene el rectángulo de colisión."""
        rect = self.enemy.get_rect()
        self.assertEqual(rect.centerx, 100)
        self.assertEqual(rect.centery, 100)
    
    def test_enemy_moves_towards_player(self):
        """Verifica que el enemigo se mueve hacia el jugador."""
        initial_distance = ((self.enemy.x - self.player.x)**2 + 
                          (self.enemy.y - self.player.y)**2)**0.5
        
        self.enemy.update(self.player, None)
        
        final_distance = ((self.enemy.x - self.player.x)**2 + 
                         (self.enemy.y - self.player.y)**2)**0.5
        
        self.assertLess(final_distance, initial_distance)


if __name__ == '__main__':
    unittest.main()
