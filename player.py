from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH
import pygame

class Player(CircleShape):
    def __init__(self, x:int, y:int) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation:int = 0
    
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen:pygame.Surface):
        color:str = "white" 
        points:list[pygame.Vector2] = self.triangle()
        line_width:int = LINE_WIDTH
        pygame.draw.polygon(screen, color, points, line_width)
    
