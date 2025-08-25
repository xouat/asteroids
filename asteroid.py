import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, time_delta):
        self.position += self.velocity * time_delta

    def split(self):        
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            dispersion = random.uniform(20,50)
            # new_velocity_1 = self.velocity.rotate(dispersion)
            split_1 = Asteroid(self.position[0], self.position[1], self.radius - ASTEROID_MIN_RADIUS)
            split_1.velocity = self.velocity.rotate(dispersion) * 1.2
            split_2 = Asteroid(self.position[0], self.position[1], self.radius - ASTEROID_MIN_RADIUS)
            split_2.velocity = self.velocity.rotate(dispersion * -1) * 1.2
        self.kill()