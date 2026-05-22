### Import Libraries ###

import sys
import pygame
from tokenize import group

from constants import SCREEN_WIDTH, SCREEN_HEIGHT

from logger import log_state
from logger import log_event

from player import Player

from asteroid import Asteroid
from asteroidfield import AsteroidField

from shot import Shot





def main():
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    pygame.time.Clock()
    dt = 0.0

    ### Anti Clutter Code ###
    asteroids = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)


    ### Game Window Setup ###
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    Clock = pygame.time.Clock()



    
    ### Main Game Loop ###
    while True:
        ### Screen Refresh ###
        log_state()
        screen.fill("black")
        for drawing in drawable:
            drawing.draw(screen)
        updatable.update(dt)
        if player.shoot_cooldown > 0:
            player.shoot_cooldown -= dt
        for shot in shots:
            for asteroid in asteroids:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        pygame.display.flip()
        ### Event Handling ###
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # Frame rate control
        # Returns milliseconds, divided by 1000 to get seconds
        dt = Clock.tick(60) / 1000



if __name__ == "__main__":
    main()
