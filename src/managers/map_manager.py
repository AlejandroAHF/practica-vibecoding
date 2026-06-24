"""MapManager - Gestor del mapa."""
import pygame


class MapManager:
    """
    Gestiona el mapa del juego.
    
    Attributes:
        width: Ancho del mapa
        height: Alto del mapa
        tile_size: Tamaño de cada casilla
        walls: Lista de paredes
    """
    
    def __init__(self, width=800, height=600, tile_size=20):
        """
        Inicializa el gestor del mapa.
        
        Args:
            width: Ancho de la pantalla
            height: Alto de la pantalla
            tile_size: Tamaño de cada casilla
        """
        self.width = width
        self.height = height
        self.tile_size = tile_size
        self.walls = self._create_walls()
    
    def _create_walls(self):
        """Crea las paredes del laberinto."""
        walls = []
        
        # Bordes
        # Pared superior
        for x in range(0, self.width, self.tile_size):
            walls.append(pygame.Rect(x, 0, self.tile_size, self.tile_size))
        
        # Pared inferior
        for x in range(0, self.width, self.tile_size):
            walls.append(pygame.Rect(x, self.height - self.tile_size, self.tile_size, self.tile_size))
        
        # Pared izquierda
        for y in range(0, self.height, self.tile_size):
            walls.append(pygame.Rect(0, y, self.tile_size, self.tile_size))
        
        # Pared derecha
        for y in range(0, self.height, self.tile_size):
            walls.append(pygame.Rect(self.width - self.tile_size, y, self.tile_size, self.tile_size))
        
        # Paredes interiores (laberinto simple)
        # Obstáculo central horizontal superior
        for x in range(200, 600, self.tile_size):
            walls.append(pygame.Rect(x, 150, self.tile_size, self.tile_size))
        
        # Obstáculo central horizontal inferior
        for x in range(200, 600, self.tile_size):
            walls.append(pygame.Rect(x, 420, self.tile_size, self.tile_size))
        
        # Obstáculo central vertical izquierda
        for y in range(150, 420, self.tile_size):
            walls.append(pygame.Rect(250, y, self.tile_size, self.tile_size))
        
        # Obstáculo central vertical derecha
        for y in range(150, 420, self.tile_size):
            walls.append(pygame.Rect(550, y, self.tile_size, self.tile_size))
        
        return walls
    
    def draw(self, surface):
        """
        Dibuja el mapa.
        
        Args:
            surface: Superficie de Pygame
        """
        for wall in self.walls:
            pygame.draw.rect(surface, (33, 33, 222), wall)
    
    def get_walls(self):
        """Retorna las paredes del mapa."""
        return self.walls
    
    def is_wall(self, rect):
        """
        Verifica si hay una colisión con alguna pared.
        
        Args:
            rect: Rectángulo a verificar
            
        Returns:
            True si hay colisión, False en caso contrario
        """
        for wall in self.walls:
            if rect.colliderect(wall):
                return True
        return False
