"""Moving asteroid sprites and split behavior."""

import random

import pygame

from circle_shape import CircleShape
from constants import (
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    LINE_WIDTH,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)


class Asteroid(CircleShape):
    """Circular hazard that splits into faster, smaller children when hit."""

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        if self.is_outside_bounds(SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_MAX_RADIUS):
            self.kill()

    def split(self) -> None:
        """Destroy this asteroid and create two children when large enough."""
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        new_angle = random.uniform(20, 50)
        vector_a = self.velocity.rotate(new_angle)
        vector_b = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_1.velocity = vector_a * 1.2
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2.velocity = vector_b * 1.2
