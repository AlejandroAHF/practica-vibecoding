"""Clase Dot - Representa puntos coleccionables."""
import pygame


class Dot:
    """
    Representa un punto consumible.
    
    Atributos:
        x: Posición X
        y: Posición Y
        consumed: Estado de consumición
    """
    
    def __init__(self, x, y):
        """
        Inicializa un punto.
        
        Args:
            x: Posición X
            y: Posición Y
        """
        self.x = x
        self.y = y
        self.radius = 3
        self.consumed = False
    
    def draw(self, surface):
        """
        Dibuja el punto.
        
        Args:
            surface: Superficie de Pygame
        """
        if not self.consumed:
            pygame.draw.circle(surface, (255, 200, 150), (int(self.x), int(self.y)), self.radius)
    
    def consume(self):
        """Consume el punto."""
        self.consumed = True
    
    def get_rect(self):
        """Retorna el rectángulo de colisión."""
        if self.consumed:
            return None
        return pygame.Rect(self.x - self.radius, self.y - self.radius, 
                          self.radius * 2, self.radius * 2)
