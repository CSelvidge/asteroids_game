import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x, y, radius, is_split = False, times_split = 0):
        super().__init__(x, y, radius)
        self.is_split = is_split
        self.times_split = times_split

    def draw(self, screen):
        pygame.draw.circle(screen, "white",  self.position, self.radius, 2)

    def update(self, dt):
        self.position = self.position + (self.velocity * dt)

    def split(self) -> int:
        pygame.sprite.Sprite.kill(self)

        if self.radius <= ASTEROID_MIN_RADIUS:
            if not self.is_split:
                return 10
            return int((self.times_split * 1.5) * 10)
        
        log_event("asteroid_split")

        is_split = True
        times_split = self.times_split + 1

        split_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        primary_asteroid = Asteroid(self.position.x, self.position.y, new_radius, is_split, times_split)
        secondary_asteroid = Asteroid(self.position.x, self.position.y, new_radius, is_split, times_split)

        primary_asteroid.velocity = self.velocity.rotate(split_angle) * ASTEROID_SPLIT_ACCELERATION
        secondary_asteroid.velocity = self.velocity.rotate(-split_angle) * ASTEROID_SPLIT_ACCELERATION
        return 0
    