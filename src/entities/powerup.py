"""Clase PowerUp - Representa potenciadores."""
import pygame


class PowerUp:
    """
    Representa un potenciador.
    
    Atributos:
        x: Posición X
        y: Posición Y
        active: Estado de actividad
    """
    
    def __init__(self, x, y):
        """
        Inicializa un Power-Up.
        
        Args:
            x: Posición X
            y: Posición Y
        """
        self.x = x
        self.y = y
        self.radius = 8
        self.active = True
        self.animation_counter = 0
    
    def update(self):
        """Actualiza la animación del Power-Up."""
        self.animation_counter = (self.animation_counter + 1) % 20
    
    def draw(self, surface):
        """
        Dibuja el Power-Up.
        
        Args:
            surface: Superficie de Pygame
        """
        if self.active:
            # Animación de tamaño
            size = self.radius + (self.animation_counter % 10) // 5
            pygame.draw.circle(surface, (100, 255, 100), (int(self.x), int(self.y)), size)
    
    def activate(self):
        """Activa el Power-Up."""
        self.active = True
    
    def deactivate(self):
        """Desactiva el Power-Up."""
        self.active = False
    
    def get_rect(self):
        """Retorna el rectángulo de colisión."""
        if not self.active:
            return None
        return pygame.Rect(self.x - self.radius, self.y - self.radius, 
                          self.radius * 2, self.radius * 2)
