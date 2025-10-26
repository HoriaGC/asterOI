import pygame, random
from constants import *
from circleshape import *
from player import *



class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        angle = random.uniform(20, 51)

        a = self.velocity.rotate(-angle)
        b = self.velocity.rotate(angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_rad)
        asteroid1.velocity = a * 1.2
        asteroid1 = Asteroid(self.position.x, self.position.y, new_rad)
        asteroid1.velocity = b * 1.2