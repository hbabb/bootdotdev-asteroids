import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def is_outside_bounds(
        self, width: float, height: float, margin: float = 0.0
    ) -> bool:
        """Return whether the sprite center passed the padded play area."""
        return (
            self.position.x < -margin
            or self.position.x > width + margin
            or self.position.y < -margin
            or self.position.y > height + margin
        )

    def collides_with(self, other: "CircleShape") -> bool:
        return self.position.distance_to(other.position) <= self.radius + other.radius