"""Clase Game - Motor principal del juego."""
import pygame
from src.entities import Player, Enemy, Dot, PowerUp
from src.managers import MapManager, CollisionManager, ScoreManager


class Game:
    """
    Controlador principal del videojuego Pac-Man.
    
    Attributes:
        running: Estado de ejecución
        screen: Pantalla de Pygame
        clock: Reloj para control de FPS
        score_manager: Gestor de puntuación
    """
    
    def __init__(self, width=800, height=600, fps=60):
        """
        Inicializa el juego.
        
        Args:
            width: Ancho de la pantalla
            height: Alto de la pantalla
            fps: Fotogramas por segundo
        """
        # Inicializar Pygame
        pygame.init()
        
        # Configuración de pantalla
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Pac-Man Python")
        self.clock = pygame.time.Clock()
        self.fps = fps
        self.running = True
        
        # Estados del juego
        self.game_state = "playing"  # playing, game_over, victory
        
        # Gestores
        self.map_manager = MapManager(width, height)
        self.collision_manager = CollisionManager(self.map_manager)
        self.score_manager = ScoreManager()
        
        # Entidades
        self.player = Player(width // 2, height - 100)
        self.enemies = self._create_enemies()
        self.dots = self._create_dots()
        self.powerups = self._create_powerups()
    
    def _create_enemies(self):
        """Crea los enemigos del juego."""
        enemies = []
        enemy_positions = [
            (100, 100),
            (self.width - 100, 100),
            (100, self.height - 150),
            (self.width - 100, self.height - 150)
        ]
        
        for pos in enemy_positions:
            enemies.append(Enemy(pos[0], pos[1]))
        
        return enemies
    
    def _create_dots(self):
        """Crea los puntos del juego."""
        dots = []
        tile_size = 20
        
        for x in range(40, self.width - 40, tile_size * 2):
            for y in range(40, self.height - 100, tile_size * 2):
                # Evitar crear puntos en paredes
                rect = pygame.Rect(x - 5, y - 5, 10, 10)
                if not self.map_manager.is_wall(rect):
                    dots.append(Dot(x, y))
        
        return dots
    
    def _create_powerups(self):
        """Crea los Power-Ups del juego."""
        powerups = []
        powerup_positions = [
            (100, self.height // 2),
            (self.width - 100, self.height // 2),
        ]
        
        for pos in powerup_positions:
            powerups.append(PowerUp(pos[0], pos[1]))
        
        return powerups
    
    def handle_events(self):
        """Maneja los eventos del juego."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE and self.game_state != "playing":
                    self.restart()
    
    def update(self):
        """Actualiza la lógica del juego."""
        if self.game_state == "playing":
            # Obtener teclas presionadas
            keys = pygame.key.get_pressed()
            
            # Actualizar jugador
            self.player.update(keys, self.collision_manager)
            
            # Actualizar enemigos
            for enemy in self.enemies:
                enemy.update(self.player, self.collision_manager)
            
            # Actualizar Power-Ups
            for powerup in self.powerups:
                powerup.update()
            
            # Verificar colisiones: jugador-puntos
            consumed_dots = self.collision_manager.check_player_dot_collision(self.player, self.dots)
            for dot in consumed_dots:
                self.score_manager.eat_dot()
            
            # Verificar colisiones: jugador-Power-Ups
            collected_powerups = self.collision_manager.check_player_powerup_collision(self.player, self.powerups)
            for powerup in collected_powerups:
                self.player.activate_powerup()
                for enemy in self.enemies:
                    enemy.make_vulnerable()
            
            # Verificar colisiones: jugador-enemigos
            enemies_hit = self.collision_manager.check_player_enemy_collision(self.player, self.enemies)
            for hit_type, enemy in enemies_hit:
                if hit_type == 'eaten':
                    self.score_manager.eat_enemy()
                elif hit_type == 'damage':
                    self.score_manager.lose_life()
                    self.player.respawn()
                    for en in self.enemies:
                        en.respawn()
            
            # Actualizar estado de vulnerabilidad de enemigos
            if not self.player.is_powered:
                for enemy in self.enemies:
                    enemy.make_safe()
            
            # Verificar victoria
            remaining_dots = sum(1 for dot in self.dots if not dot.consumed)
            if remaining_dots == 0:
                self.game_state = "victory"
                self.score_manager.level_completed()
            
            # Verificar derrota
            if self.score_manager.is_game_over():
                self.game_state = "game_over"
    
    def render(self):
        """Renderiza los elementos en pantalla."""
        # Limpiar pantalla
        self.screen.fill((0, 0, 0))
        
        # Dibujar mapa
        self.map_manager.draw(self.screen)
        
        # Dibujar puntos
        for dot in self.dots:
            dot.draw(self.screen)
        
        # Dibujar Power-Ups
        for powerup in self.powerups:
            powerup.draw(self.screen)
        
        # Dibujar jugador
        self.player.draw(self.screen)
        
        # Dibujar enemigos
        for enemy in self.enemies:
            enemy.draw(self.screen)
        
        # Dibujar HUD
        self._draw_hud()
        
        # Dibujar pantalla final si aplica
        if self.game_state == "game_over":
            self._draw_game_over()
        elif self.game_state == "victory":
            self._draw_victory()
        
        # Actualizar pantalla
        pygame.display.flip()
    
    def _draw_hud(self):
        """Dibuja la interfaz de usuario."""
        font = pygame.font.Font(None, 36)
        
        # Puntuación
        score_text = font.render(f"Score: {self.score_manager.get_score()}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))
        
        # Vidas
        lives_text = font.render(f"Lives: {self.score_manager.get_lives()}", True, (255, 255, 255))
        self.screen.blit(lives_text, (self.width - 250, 10))
        
        # Power-Up timer
        if self.player.is_powered:
            timer_seconds = self.player.power_timer / 60
            timer_text = font.render(f"Power: {timer_seconds:.1f}s", True, (100, 255, 100))
            self.screen.blit(timer_text, (self.width // 2 - 80, 10))
    
    def _draw_game_over(self):
        """Dibuja la pantalla de fin de juego."""
        font_large = pygame.font.Font(None, 72)
        font_small = pygame.font.Font(None, 36)
        
        game_over_text = font_large.render("GAME OVER", True, (255, 0, 0))
        final_score_text = font_small.render(f"Final Score: {self.score_manager.get_score()}", True, (255, 255, 255))
        restart_text = font_small.render("Press SPACE to restart", True, (255, 255, 255))
        
        self.screen.blit(game_over_text, 
                        (self.width // 2 - 200, self.height // 2 - 100))
        self.screen.blit(final_score_text, 
                        (self.width // 2 - 150, self.height // 2))
        self.screen.blit(restart_text, 
                        (self.width // 2 - 150, self.height // 2 + 60))
    
    def _draw_victory(self):
        """Dibuja la pantalla de victoria."""
        font_large = pygame.font.Font(None, 72)
        font_small = pygame.font.Font(None, 36)
        
        victory_text = font_large.render("VICTORY!", True, (0, 255, 0))
        final_score_text = font_small.render(f"Final Score: {self.score_manager.get_score()}", True, (255, 255, 255))
        restart_text = font_small.render("Press SPACE to restart", True, (255, 255, 255))
        
        self.screen.blit(victory_text, 
                        (self.width // 2 - 180, self.height // 2 - 100))
        self.screen.blit(final_score_text, 
                        (self.width // 2 - 150, self.height // 2))
        self.screen.blit(restart_text, 
                        (self.width // 2 - 150, self.height // 2 + 60))
    
    def restart(self):
        """Reinicia el juego."""
        self.game_state = "playing"
        self.score_manager.reset()
        self.player = Player(self.width // 2, self.height - 100)
        self.enemies = self._create_enemies()
        self.dots = self._create_dots()
        self.powerups = self._create_powerups()
    
    def run(self):
        """Ejecuta el ciclo principal del juego."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(self.fps)
        
        pygame.quit()
