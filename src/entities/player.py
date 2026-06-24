"""Clase Player - Representa al jugador."""
import pygame


class Player:
    """
    Representa al personaje controlado por el jugador.
    
    Atributos:
        x: Posición X del jugador
        y: Posición Y del jugador
        speed: Velocidad de movimiento
        direction: Dirección actual de movimiento
        is_powered: Estado de activación del Power-Up
        mouth_open: Estado de apertura de boca para animación
    """
    
    def __init__(self, x, y, speed=5):
        """
        Inicializa el jugador.
        
        Args:
            x: Posición inicial X
            y: Posición inicial Y
            speed: Velocidad de movimiento
        """
        self.x = x
        self.y = y
        self.speed = speed
        self.radius = 15
        self.direction = (0, 0)
        self.next_direction = (0, 0)
        self.is_powered = False
        self.power_timer = 0
        self.mouth_angle = 0
        self.start_x = x
        self.start_y = y
    
    def update(self, keys, collision_manager=None):
        """
        Actualiza la posición del jugador.
        
        Args:
            keys: Teclas presionadas
            collision_manager: Gestor de colisiones
        """
        # Actualizar dirección basada en entrada
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.next_direction = (0, -self.speed)
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.next_direction = (0, self.speed)
        elif keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.next_direction = (-self.speed, 0)
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.next_direction = (self.speed, 0)
        
        # Intentar mover en la próxima dirección
        if self.next_direction != (0, 0):
            new_x = self.x + self.next_direction[0]
            new_y = self.y + self.next_direction[1]
            
            if collision_manager is None or collision_manager.can_move(new_x, new_y, self.radius):
                self.x = new_x
                self.y = new_y
                self.direction = self.next_direction
        else:
            # Continuar en dirección actual si es posible
            if self.direction != (0, 0):
                new_x = self.x + self.direction[0]
                new_y = self.y + self.direction[1]
                
                if collision_manager is None or collision_manager.can_move(new_x, new_y, self.radius):
                    self.x = new_x
                    self.y = new_y
        
        # Actualizar animación de boca
        if self.direction != (0, 0):
            self.mouth_angle = (self.mouth_angle + 2) % 30
        
        # Actualizar Power-Up
        if self.is_powered:
            self.power_timer -= 1
            if self.power_timer <= 0:
                self.deactivate_powerup()
    
    def draw(self, surface):
        """
        Dibuja al jugador en la pantalla.
        
        Args:
            surface: Superficie de Pygame donde dibujar
        """
        # Color basado en estado
        color = (255, 255, 100) if self.is_powered else (255, 255, 0)
        
        # Dibujar cuerpo
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.radius)
        
        # Dibujar boca
        mouth_size = int(self.mouth_angle)
        if self.direction != (0, 0):
            # Calcular ángulo de rotación basado en dirección
            if self.direction[0] > 0:  # Derecha
                angle = 0
            elif self.direction[0] < 0:  # Izquierda
                angle = 180
            elif self.direction[1] > 0:  # Abajo
                angle = 270
            else:  # Arriba
                angle = 90
            
            # Dibujar apertura de boca (simplificado)
            pygame.draw.polygon(surface, (0, 0, 0), [
                (self.x, self.y),
                (self.x + 5, self.y - 5),
                (self.x + 5, self.y + 5)
            ])
    
    def eat_dot(self, score_manager):
        """Consume un punto."""
        if score_manager:
            score_manager.add_score(10)
    
    def eat_enemy(self, score_manager):
        """Consume un enemigo durante Power-Up."""
        if self.is_powered and score_manager:
            score_manager.add_score(100)
    
    def activate_powerup(self):
        """Activa el Power-Up."""
        self.is_powered = True
        self.power_timer = 600  # 10 segundos a 60 FPS
    
    def deactivate_powerup(self):
        """Desactiva el Power-Up."""
        self.is_powered = False
        self.power_timer = 0
    
    def respawn(self):
        """Reinicia la posición del jugador."""
        self.x = self.start_x
        self.y = self.start_y
        self.direction = (0, 0)
        self.next_direction = (0, 0)
        self.deactivate_powerup()
    
    def get_rect(self):
        """Retorna el rectángulo de colisión."""
        return pygame.Rect(self.x - self.radius, self.y - self.radius, 
                          self.radius * 2, self.radius * 2)
