import pygame 
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    print("Starting Asteroids!")
    screen= pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fps= pygame.time.Clock()
    dt= 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    jugador = Player(x, y)
    asteroids = pygame.sprite.Group(Asteroid())
    updateable = pygame.sprite.Group(jugador)
    drawable = pygame.sprite.Group(jugador)
    Player.containers = (updateable, drawable)
    Asteroid.containers = (asteroids, updateable, drawable)
    AsteroidField.containers (updateable)
    new_field = AsteroidField()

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