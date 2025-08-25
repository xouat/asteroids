import pygame
from player import Player, Shot
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField
from constants import *

def main():  
    pygame.init
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    FPS_clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    my_player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    field = AsteroidField()
    
    # ----- GAME LOOP STARTS -----------------
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)   
        for asteroid in asteroids:
            if asteroid.collide_check(my_player) == True:
                raise SystemExit("Game over!") 
            for shot in shots:
                if asteroid.collide_check(shot) == True:
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        dt = FPS_clock.tick(60) / 1000
  
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
