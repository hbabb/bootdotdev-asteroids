"""Regression tests for frame-level collision resolution."""

from types import SimpleNamespace

import pygame
import pytest

import asteroid as asteroid_module
import main as main_module
from asteroid import Asteroid
from constants import ASTEROID_MIN_RADIUS
from main import resolve_collisions
from player import Player
from shot import Shot


@pytest.fixture(autouse=True)
def disable_event_logging(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep collision tests isolated from diagnostic log files."""
    monkeypatch.setattr(main_module, "log_event", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(asteroid_module, "log_event", lambda *_args, **_kwargs: None)


def test_player_collision_reports_game_over(sprite_groups: SimpleNamespace) -> None:
    player = Player(100, 100)
    Asteroid(100, 100, ASTEROID_MIN_RADIUS)

    assert resolve_collisions(player, sprite_groups.asteroids, sprite_groups.shots)


def test_shot_destroys_minimum_asteroid(sprite_groups: SimpleNamespace) -> None:
    player = Player(500, 500)
    Asteroid(100, 100, ASTEROID_MIN_RADIUS)
    Shot(100, 100)

    game_over = resolve_collisions(
        player, sprite_groups.asteroids, sprite_groups.shots
    )

    assert not game_over
    assert len(sprite_groups.asteroids) == 0
    assert len(sprite_groups.shots) == 0


def test_two_overlapping_shots_split_asteroid_only_once(
    monkeypatch: pytest.MonkeyPatch,
    sprite_groups: SimpleNamespace,
) -> None:
    monkeypatch.setattr(asteroid_module.random, "uniform", lambda _low, _high: 30)
    player = Player(500, 500)
    parent = Asteroid(100, 100, ASTEROID_MIN_RADIUS * 3)
    parent.velocity = pygame.Vector2(100, 0)
    Shot(100, 100)
    Shot(100, 100)

    game_over = resolve_collisions(
        player, sprite_groups.asteroids, sprite_groups.shots
    )

    assert not game_over
    assert len(sprite_groups.asteroids) == 2
    assert all(
        asteroid.radius == ASTEROID_MIN_RADIUS * 2
        for asteroid in sprite_groups.asteroids
    )
    assert len(sprite_groups.shots) == 1
