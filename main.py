import pygame
from logger import *
from constants import *
from player import Player
from asteroid import Asteroid
from astrofield import AsteroidField

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    Player.containers=(updatable,drawable)
    p1 = Player((SCREEN_WIDTH)/2,(SCREEN_HEIGHT)/2)
    asteroids=pygame.sprite.Group()
    Asteroid.containers=(asteroids,updatable,drawable)
    AsteroidField.containers=(updatable)
    af=AsteroidField()
    
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("Black")
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt =clock.tick(60) / 1000
        print(dt)
       
if __name__ == "__main__":
    main()
