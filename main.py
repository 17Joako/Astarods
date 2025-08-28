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
    updateable = pygame.sprite.Group(jugador)
    drawable = pygame.sprite.Group(jugador)
    Player.containers = updateable, drawable
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updateable.update(dt)
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        dt= (fps.tick(60)) / 1000
        
    pass

if __name__ == "__main__":
    main()