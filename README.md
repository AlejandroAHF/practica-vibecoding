# Pac-Man Python

Un videojuego inspirado en Pac-Man desarrollado con Python y Pygame.

## Descripción

El jugador controla una esfera amarilla con boca que debe recorrer un laberinto consumiendo todos los puntos para completar el nivel. Enemigos con forma de pulpo persiguen constantemente al jugador. El juego ofrece Power-Ups para temporalmente devorar enemigos.

## Características

- Movimiento fluido del jugador en 4 direcciones
- Sistema de enemigos perseguidores con IA
- Colección de puntos y sistema de puntuación
- Power-Ups que hacen enemigos vulnerables
- Sistema de vidas (3 vidas iniciales)
- Detección de colisiones
- Pantallas de victoria y derrota
- Interfaz de usuario (HUD)

## Instalación

1. Clonar o descargar el proyecto
2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py
```

## Controles

- **W / Flecha Arriba**: Mover arriba
- **S / Flecha Abajo**: Mover abajo
- **A / Flecha Izquierda**: Mover izquierda
- **D / Flecha Derecha**: Mover derecha
- **ESC**: Salir del juego

## Sistema de Puntuación

| Evento | Puntos |
|--------|--------|
| Comer punto | +10 |
| Comer enemigo | +100 |
| Completar nivel | +500 |

## Estructura del Proyecto

```
pacman-python/
├── assets/
│   ├── images/
│   └── sounds/
├── src/
│   ├── entities/
│   │   ├── __init__.py
│   │   ├── player.py
│   │   ├── enemy.py
│   │   ├── dot.py
│   │   └── powerup.py
│   ├── managers/
│   │   ├── __init__.py
│   │   ├── map_manager.py
│   │   ├── collision_manager.py
│   │   └── score_manager.py
│   ├── states/
│   │   ├── __init__.py
│   │   └── game_state.py
│   └── maps/
│       ├── __init__.py
│       └── classic_map.py
├── tests/
│   ├── __init__.py
│   ├── test_player.py
│   ├── test_enemy.py
│   └── test_score.py
├── main.py
├── requirements.txt
└── README.md
```

## Autor

Equipo de Desarrollo

# prompts utilizados en la creacion de este proyecto

 - 1.Rol: actua como desarrollador de videojuegos senior

    Tarea: haz un archivo de requerimirntos tipo .md con filosoia de sdd, el proyecto es de un juego de pacman en python.

    contexto del juego: el jugador maneja una pelota que tiene una boca, para ganar el jugador debe de comer todos los puntos(cuando me refiero a puntos son literalmente a eso) que esten en el mapa, los enemigos son pulpos que persiguen al jugador, si los enemigos colisionan con el jugador, el jugador perdera una vida de tres, en el mapa abran power ups que le permitiran comer a los enemigos, y los enemigos apareceran en un punto de respawn despues de ser deborados 

 - 2.en base a los requerimientos dame el archivo de diseño de la fase 2 de sdd

 - 3.ahora en base a lo anterior, dame el archivo .md con las tareas a seguir para la creacion del codigo del proyecto