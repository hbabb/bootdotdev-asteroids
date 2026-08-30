"""Characterization tests for player movement and shooting."""

from types import SimpleNamespace

import pygame
import pytest

from constants import (
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
)
from player import Player


def assert_vector_close(actual: pygame.Vector2, expected: pygame.Vector2) -> None:
    """Assert both vector components while retaining useful pytest output."""
    assert actual.x == pytest.approx(expected.x)
    assert actual.y == pytest.approx(expected.y)


def test_rotate_and_move_follow_player_heading() -> None:
    player = Player(100, 100)

    player.rotate(0.25)
    player.move(0.25)

    assert player.rotation == pytest.approx(PLAYER_TURN_SPEED * 0.25)
    expected_direction = pygame.Vector2(0, 1).rotate(player.rotation)
    expected_position = (
        pygame.Vector2(100, 100) + expected_direction * PLAYER_SPEED * 0.25
    )
    assert_vector_close(player.position, expected_position)


def test_shoot_uses_heading_and_enforces_cooldown(
    sprite_groups: SimpleNamespace,
) -> None:
    player = Player(100, 100)
    player.rotation = 90

    player.shoot()

    shot = sprite_groups.shots.sprites()[0]
    assert shot.position == player.position
    assert_vector_close(
        shot.velocity,
        pygame.Vector2(0, 1).rotate(player.rotation) * PLAYER_SHOOT_SPEED,
    )
    assert player.shot_cooldown_timer == PLAYER_SHOOT_COOLDOWN_SECONDS

    player.shoot()
    assert len(sprite_groups.shots) == 1

    player.shot_cooldown_timer = 0
    player.shoot()
    assert len(sprite_groups.shots) == 2
