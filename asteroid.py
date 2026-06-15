import random
from circleshape import CircleShape
from constants import (
    LINE_WIDTH, 
    ASTEROID_MIN_RADIUS
)
from logger import log_event

import pygame
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen:pygame.Surface):
        color = "white"
        center = self.position
        radius = self.radius
        width = LINE_WIDTH
        pygame.draw.circle(screen, color, center, radius, width)

    def update(self, dt: float):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        a1_velocity = self.velocity.rotate(angle)
        a2_velocity = self.velocity.rotate(-angle)
        radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, radius)
        a1.velocity = a1_velocity * 1.2
        a2 = Asteroid(self.position.x, self.position.y, radius)
        a2.velocity = a2_velocity * 1.2