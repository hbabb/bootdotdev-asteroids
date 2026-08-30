"""Characterization tests for asteroid field spawning."""

from types import SimpleNamespace

import pygame

from asteroidfield import AsteroidField


def test_spawn_creates_asteroid_with_requested_state(
    sprite_groups: SimpleNamespace,
) -> None:
    field = AsteroidField()
    position = pygame.Vector2(10, 20)
    velocity = pygame.Vector2(30, 40)

    field.spawn(50, position, velocity)

    asteroid = sprite_groups.asteroids.sprites()[0]
    assert asteroid.radius == 50
    assert asteroid.position == position
    assert asteroid.velocity == velocity
