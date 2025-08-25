from circleshape import CircleShape
from shot import Shot
import pygame 
from constants import *

class Player(CircleShape):
    def __init__(self, X, Y):
        super().__init__(X, Y, PLAYER_RADIUS)
        self.rotation = 0
        self.rotate_coeff = 3
        self.shoot_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate(self, time_delta):
        self.rotation += PLAYER_TURN_SPEED * time_delta

    def move(self, time_delta):
        direction = pygame.Vector2(0,1).rotate(self.rotation)
        self.position += direction * PLAYER_SPEED * time_delta

    def update(self, time_delta):
        keys = pygame.key.get_pressed()
        self.shoot_timer -= time_delta
        if self.shoot_timer < 0:
            self.shoot_timer = 0
        if keys[pygame.K_a]:
            self.rotate(time_delta * -1 * self.rotate_coeff)
        if keys[pygame.K_d]:
            self.rotate(time_delta * self.rotate_coeff)
        if keys[pygame.K_w]:
            self.move(time_delta)
        if keys[pygame.K_s]:
            self.move(time_delta * -1)
        if keys[pygame.K_SPACE]:
            if self.shoot_timer == 0:
                self.shoot()
                self.shoot_timer += PLAYER_SHOOT_COOLDOWN
            
        
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def shoot(self):
        new_shot = Shot(self.position[0], self.position[1])
        new_shot.velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        
            

