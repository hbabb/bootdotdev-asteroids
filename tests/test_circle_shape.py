"""Tests for circular collision geometry."""

from circle_shape import CircleShape


def test_overlapping_circles_collide() -> None:
    first = CircleShape(0, 0, 10)
    second = CircleShape(5, 0, 10)

    assert first.collides_with(second)


def test_tangent_circles_collide() -> None:
    first = CircleShape(0, 0, 10)
    second = CircleShape(20, 0, 10)

    assert first.collides_with(second)


def test_separated_circles_do_not_collide() -> None:
    first = CircleShape(0, 0, 10)
    second = CircleShape(20.01, 0, 10)

    assert not first.collides_with(second)
