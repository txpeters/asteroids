import pygame
from circleshape import CircleShape
from constants import (SHOT_RADIUS, LINE_WIDTH)

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen:pygame.Surface):
        color = "white"
        center = self.position
        radius = self.radius
        width = LINE_WIDTH
        pygame.draw.circle(screen, color, center, radius, width)

    def update(self, dt: float):
        self.position += (self.velocity * dt)
