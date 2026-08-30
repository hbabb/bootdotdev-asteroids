"""Characterization tests for asteroid movement and splitting."""

from types import SimpleNamespace

import pygame
import pytest

import asteroid as asteroid_module
from asteroid import Asteroid
from constants import ASTEROID_MIN_RADIUS


def assert_vector_close(actual: pygame.Vector2, expected: pygame.Vector2) -> None:
    """Assert both vector components while retaining useful pytest output."""
    assert actual.x == pytest.approx(expected.x)
    assert actual.y == pytest.approx(expected.y)


def test_update_moves_asteroid_by_velocity() -> None:
    asteroid = Asteroid(10, 20, ASTEROID_MIN_RADIUS)
    asteroid.velocity = pygame.Vector2(40, -10)

    asteroid.update(0.5)

    assert_vector_close(asteroid.position, pygame.Vector2(30, 15))


def test_minimum_asteroid_dies_without_children(
    sprite_groups: SimpleNamespace,
) -> None:
    asteroid = Asteroid(10, 20, ASTEROID_MIN_RADIUS)

    asteroid.split()

    assert not asteroid.alive()
    assert len(sprite_groups.asteroids) == 0


def test_larger_asteroid_splits_into_two_children(
    monkeypatch: pytest.MonkeyPatch,
    sprite_groups: SimpleNamespace,
) -> None:
    monkeypatch.setattr(asteroid_module.random, "uniform", lambda _low, _high: 30)
    monkeypatch.setattr(asteroid_module, "log_event", lambda *_args, **_kwargs: None)
    parent = Asteroid(10, 20, ASTEROID_MIN_RADIUS * 3)
    parent.velocity = pygame.Vector2(100, 0)

    parent.split()

    children = sorted(sprite_groups.asteroids, key=lambda child: child.velocity.y)
    assert not parent.alive()
    assert len(children) == 2
    assert all(child.position == pygame.Vector2(10, 20) for child in children)
    assert all(child.radius == ASTEROID_MIN_RADIUS * 2 for child in children)
    assert_vector_close(children[0].velocity, parent.velocity.rotate(-30) * 1.2)
    assert_vector_close(children[1].velocity, parent.velocity.rotate(30) * 1.2)
