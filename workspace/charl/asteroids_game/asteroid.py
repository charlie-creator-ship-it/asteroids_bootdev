import pygame 
import random
from logger import log_event
from circleshape import CircleShape
from constants import (
        LINE_WIDTH,
        ASTEROID_MIN_RADIUS,
        ASTEROID_KINDS,
        ASTEROID_SPAWN_RATE_SECONDS,
        ASTEROID_MAX_RADIUS,
        )

class Asteroid(CircleShape): 
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None: 
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt:float) -> None: 
        self.position += (self.velocity * dt)

    def split(self) -> None:
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            new_asteroid1_movement = pygame.math.Vector2.rotate(self.velocity, random_angle) 
            new_asteroid2_movement = pygame.math.Vector2.rotate(self.velocity, -random_angle)
            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid1.velocity = (new_asteroid1_movement * 1.2)
            new_asteroid2.velocity = (new_asteroid2_movement * 1.2)



