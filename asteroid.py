import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.move(dt)

    def move(self, dt):
        self.position += self.velocity * dt

    def split(self, field):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return;
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        new_velocity = self.velocity * 1.2
        left_velocity = new_velocity.rotate(split_angle)
        right_velocity = new_velocity.rotate(-split_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_velocity = self.velocity * 1.2
        field.spawn(new_radius, self.position, left_velocity)
        field.spawn(new_radius, self.position, right_velocity)
