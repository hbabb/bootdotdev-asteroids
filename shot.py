"""Player projectile sprites."""

import pygame

from circle_shape import CircleShape
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, SHOT_RADIUS


class Shot(CircleShape):
    """Projectile that travels until it leaves the play area."""

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt: float) -> None:
        """Move the projectile and destroy it after it leaves the screen."""
        self.position += self.velocity * dt
        if self.is_outside_bounds(SCREEN_WIDTH, SCREEN_HEIGHT, self.radius):
            self.kill()
