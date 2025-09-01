from circleshape import CircleShape
from constants import *
import pygame
class Player (CircleShape):
    def __init__(self, x, y, timer = 0):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = timer
    pass

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    pass

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)
    pass

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    pass

    def update(self, dt):
        if self.timer > 0:
            self.timer -= dt
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
    pass

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    pass

    def shoot(self):
        if self.timer <= 0:
            shot = Bullet(self.position.x, self.position.y, SHOT_RADIUS)
            shot_velocity = pygame.Vector2(0, 1)
            shot_velocity = shot_velocity.rotate(self.rotation)
            shot.velocity = shot_velocity * PLAYER_SHOOT_SPEED
            self.timer += PLAYER_SHOOT_COOLDOWN

class Bullet(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt