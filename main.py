### Import Libraries ###
from tokenize import group

import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player





def main():
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    pygame.time.Clock()
    dt = 0.0

    ### Anti Clutter Code ###
    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)


    ### Game Window Setup ###
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    Clock = pygame.time.Clock()



    
    ### Main Game Loop ###
    while True:
        ### Screen Refresh ###
        log_state()
        screen.fill("black")
        for drawing in drawable:
            drawing.draw(screen)
        updatable.update(dt)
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
