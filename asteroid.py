import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
            )
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        old_radius = self.radius
        rand = random.uniform(20, 50)
        new_1 = Asteroid(self.position.x, self.position.y, old_radius - ASTEROID_MIN_RADIUS)
        new_2 = Asteroid(self.position.x, self.position.y, old_radius - ASTEROID_MIN_RADIUS)
        new_1.velocity += pygame.Vector2.rotate(self.velocity, rand) * 1.2
        new_2.velocity += pygame.Vector2.rotate(self.velocity, -rand) * 1.2
