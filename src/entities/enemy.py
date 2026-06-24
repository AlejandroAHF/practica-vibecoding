"""Clase Enemy - Representa enemigos."""
import pygame
from math import sqrt


class Enemy:
    """
    Representa un enemigo pulpo.
    
    Atributos:
        x: Posición X
        y: Posición Y
        speed: Velocidad de movimiento
        vulnerable: Estado de vulnerabilidad
        active: Estado de actividad
    """
    
    def __init__(self, x, y, speed=3):
        """
        Inicializa un enemigo.
        
        Args:
            x: Posición inicial X
            y: Posición inicial Y
            speed: Velocidad de movimiento
        """
        self.x = x
        self.y = y
        self.speed = speed
        self.radius = 15
        self.vulnerable = False
        self.active = True
        self.respawn_timer = 0
        self.start_x = x
        self.start_y = y
        self.direction = (0, 0)
    
    def update(self, player, collision_manager=None):
        """
        Actualiza la posición del enemigo.
        
        Args:
            player: Referencia al jugador
            collision_manager: Gestor de colisiones
        """
        if not self.active:
            if self.respawn_timer > 0:
                self.respawn_timer -= 1
            else:
                self.respawn()
            return
        
        # Calcular dirección hacia el jugador
        dx = player.x - self.x
        dy = player.y - self.y
        distance = sqrt(dx*dx + dy*dy)
        
        if distance > 0:
            # Normalizar dirección
            dx = dx / distance
            dy = dy / distance
            
            # Calcular nueva posición
            new_x = self.x + dx * self.speed
            new_y = self.y + dy * self.speed
            
            if collision_manager is None or collision_manager.can_move(new_x, new_y, self.radius):
                self.x = new_x
                self.y = new_y
                self.direction = (dx, dy)
    
    def draw(self, surface):
        """
        Dibuja al enemigo.
        
        Args:
            surface: Superficie de Pygame
        """
        if not self.active:
            return
        
        # Color basado en vulnerabilidad
        color = (0, 0, 255) if self.vulnerable else (255, 100, 100)
        
        # Dibujar cuerpo (círculo)
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.radius)
        
        # Dibujar ojos
        eye_offset = 5
        pygame.draw.circle(surface, (255, 255, 255), 
                          (int(self.x - eye_offset), int(self.y - eye_offset)), 3)
        pygame.draw.circle(surface, (255, 255, 255), 
                          (int(self.x + eye_offset), int(self.y - eye_offset)), 3)
        
        # Dibujar pupilas
        pygame.draw.circle(surface, (0, 0, 0), 
                          (int(self.x - eye_offset), int(self.y - eye_offset)), 1)
        pygame.draw.circle(surface, (0, 0, 0), 
                          (int(self.x + eye_offset), int(self.y - eye_offset)), 1)
    
    def chase_player(self, player, collision_manager=None):
        """Hace que el enemigo persiga al jugador."""
        self.update(player, collision_manager)
    
    def be_eaten(self):
        """El enemigo es comido."""
        if self.vulnerable:
            self.active = False
            self.respawn_timer = 180  # 3 segundos a 60 FPS
            return True
        return False
    
    def respawn(self):
        """Reaparece el enemigo."""
        self.x = self.start_x
        self.y = self.start_y
        self.active = True
        self.vulnerable = False
        self.respawn_timer = 0
        self.direction = (0, 0)
    
    def make_vulnerable(self):
        """Hace al enemigo vulnerable."""
        self.vulnerable = True
    
    def make_safe(self):
        """Hace al enemigo seguro."""
        self.vulnerable = False
    
    def get_rect(self):
        """Retorna el rectángulo de colisión."""
        return pygame.Rect(self.x - self.radius, self.y - self.radius, 
                          self.radius * 2, self.radius * 2)
