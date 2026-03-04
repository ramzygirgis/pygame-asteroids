import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self, dt):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        vel_1 = self.velocity.rotate(angle)
        vel_2 = self.velocity.rotate(-2 * angle) # - angle?
        old_radius = self.radius

        asteroid1 = Asteroid(self.position.x, self.position.y, old_radius - ASTEROID_MIN_RADIUS)
        asteroid1.velocity = vel_1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, old_radius - ASTEROID_MIN_RADIUS)
        asteroid2.velocity = vel_2 * 1.2