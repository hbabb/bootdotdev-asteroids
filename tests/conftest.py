"""Shared fixtures for isolated Pygame sprite tests."""

from types import SimpleNamespace

import pygame
import pytest

from asteroid import Asteroid
from asteroid_field import AsteroidField
from player import Player
from shot import Shot


@pytest.fixture
def sprite_groups(monkeypatch: pytest.MonkeyPatch) -> SimpleNamespace:
    """Give each test fresh containers for every concrete sprite type."""
    groups = SimpleNamespace(
        asteroids=pygame.sprite.Group(),
        fields=pygame.sprite.Group(),
        players=pygame.sprite.Group(),
        shots=pygame.sprite.Group(),
    )

    monkeypatch.setattr(Asteroid, "containers", (groups.asteroids,), raising=False)
    monkeypatch.setattr(AsteroidField, "containers", groups.fields, raising=False)
    monkeypatch.setattr(Player, "containers", (groups.players,), raising=False)
    monkeypatch.setattr(Shot, "containers", (groups.shots,), raising=False)

    return groups
