import pygame 
from constants import *
from player import Player
def main():
    pygame.init()
    print("Starting Asteroids!")
    screen= pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fps= pygame.time.Clock()
    dt= 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    jugador = Player(x, y)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(("black"))
        jugador.draw(screen)
        jugador.update(dt)
        pygame.display.flip()
        dt= (fps.tick(60)) / 1000
        
    pass

if __name__ == "__main__":
    main()