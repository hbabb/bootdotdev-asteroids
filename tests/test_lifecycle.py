"""Regression tests for removing sprites after they leave the play area."""

from types import SimpleNamespace

import pygame

from asteroid import Asteroid
from constants import (
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    SCREEN_WIDTH,
    SHOT_RADIUS,
)
from shot import Shot


def test_shot_dies_after_fully_leaving_screen(
    sprite_groups: SimpleNamespace,
) -> None:
    shot = Shot(SCREEN_WIDTH + SHOT_RADIUS - 1, 100)
    shot.velocity = pygame.Vector2(20, 0)

    shot.update(0.1)

    assert not shot.alive()
    assert len(sprite_groups.shots) == 0


def test_outbound_asteroid_dies_beyond_spawn_margin(
    sprite_groups: SimpleNamespace,
) -> None:
    asteroid = Asteroid(-ASTEROID_MAX_RADIUS + 1, 100, ASTEROID_MIN_RADIUS)
    asteroid.velocity = pygame.Vector2(-20, 0)

    asteroid.update(0.1)

    assert not asteroid.alive()
    assert len(sprite_groups.asteroids) == 0


def test_inbound_asteroid_survives_initial_spawn_boundary(
    sprite_groups: SimpleNamespace,
) -> None:
    asteroid = Asteroid(-ASTEROID_MAX_RADIUS, 100, ASTEROID_MIN_RADIUS)
    asteroid.velocity = pygame.Vector2(20, 0)

    asteroid.update(0.1)

    assert asteroid.alive()
    assert asteroid in sprite_groups.asteroids
