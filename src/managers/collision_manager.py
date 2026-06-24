"""CollisionManager - Gestor de colisiones."""
import pygame


class CollisionManager:
    """
    Gestiona las colisiones del juego.
    
    Attributes:
        map_manager: Referencia al gestor de mapa
    """
    
    def __init__(self, map_manager):
        """
        Inicializa el gestor de colisiones.
        
        Args:
            map_manager: Referencia al gestor de mapa
        """
        self.map_manager = map_manager
    
    def can_move(self, x, y, radius):
        """
        Verifica si se puede mover a una posición.
        
        Args:
            x: Posición X
            y: Posición Y
            radius: Radio de colisión
            
        Returns:
            True si se puede mover, False en caso contrario
        """
        rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
        return not self.map_manager.is_wall(rect)
    
    def check_player_dot_collision(self, player, dots):
        """
        Verifica colisión entre jugador y puntos.
        
        Args:
            player: Jugador
            dots: Lista de puntos
            
        Returns:
            Puntos consumidos
        """
        player_rect = player.get_rect()
        consumed_dots = []
        
        for dot in dots:
            if not dot.consumed:
                dot_rect = dot.get_rect()
                if dot_rect and player_rect.colliderect(dot_rect):
                    dot.consume()
                    consumed_dots.append(dot)
        
        return consumed_dots
    
    def check_player_powerup_collision(self, player, powerups):
        """
        Verifica colisión entre jugador y Power-Ups.
        
        Args:
            player: Jugador
            powerups: Lista de Power-Ups
            
        Returns:
            Power-Ups recolectados
        """
        player_rect = player.get_rect()
        collected_powerups = []
        
        for powerup in powerups:
            if powerup.active:
                powerup_rect = powerup.get_rect()
                if powerup_rect and player_rect.colliderect(powerup_rect):
                    powerup.deactivate()
                    collected_powerups.append(powerup)
        
        return collected_powerups
    
    def check_player_enemy_collision(self, player, enemies):
        """
        Verifica colisión entre jugador y enemigos.
        
        Args:
            player: Jugador
            enemies: Lista de enemigos
            
        Returns:
            Enemigos consumidos o dañados
        """
        player_rect = player.get_rect()
        enemies_hit = []
        
        for enemy in enemies:
            if enemy.active:
                enemy_rect = enemy.get_rect()
                if player_rect.colliderect(enemy_rect):
                    if player.is_powered:
                        if enemy.be_eaten():
                            enemies_hit.append(('eaten', enemy))
                    else:
                        enemies_hit.append(('damage', enemy))
        
        return enemies_hit
