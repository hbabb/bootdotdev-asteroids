"""Characterization tests for asteroid field spawning."""

from types import SimpleNamespace

import pygame
import pytest

import asteroidfield as asteroid_field_module
from asteroidfield import AsteroidField
from constants import (
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    ASTEROID_SPAWN_RATE_SECONDS,
    SCREEN_HEIGHT,
)


@pytest.fixture
def deterministic_random(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fix every random field choice to a known first-edge spawn."""
    monkeypatch.setattr(
        asteroid_field_module.random, "choice", lambda edges: edges[0]
    )
    monkeypatch.setattr(
        asteroid_field_module.random, "uniform", lambda _low, _high: 0.5
    )

    def fixed_randint(low: int, high: int) -> int:
        values = {
            (40, 100): 50,
            (-30, 30): 0,
            (1, 3): 2,
        }
        return values[(low, high)]

    monkeypatch.setattr(asteroid_field_module.random, "randint", fixed_randint)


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


def test_update_spawns_at_exact_interval(
    deterministic_random: None,
    sprite_groups: SimpleNamespace,
) -> None:
    field = AsteroidField()

    field.update(ASTEROID_SPAWN_RATE_SECONDS)

    asteroid = sprite_groups.asteroids.sprites()[0]
    assert len(sprite_groups.asteroids) == 1
    assert asteroid.radius == ASTEROID_MIN_RADIUS * 2
    assert asteroid.position == pygame.Vector2(
        -ASTEROID_MAX_RADIUS, SCREEN_HEIGHT * 0.5
    )
    assert asteroid.velocity == pygame.Vector2(50, 0)
    assert field.spawn_timer == pytest.approx(0)


def test_update_preserves_overshoot_and_catches_up(
    deterministic_random: None,
    sprite_groups: SimpleNamespace,
) -> None:
    field = AsteroidField()

    field.update(ASTEROID_SPAWN_RATE_SECONDS * 2 + 0.1)

    assert len(sprite_groups.asteroids) == 2
    assert field.spawn_timer == pytest.approx(0.1)
