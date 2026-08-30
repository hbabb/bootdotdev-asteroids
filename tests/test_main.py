"""Tests for top-level Pygame resource management."""

import pytest

import main as game


def test_main_always_quits_pygame(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[str] = []

    monkeypatch.setattr(game.pygame, "init", lambda: calls.append("init"))
    monkeypatch.setattr(game.pygame, "quit", lambda: calls.append("quit"))

    def fail_during_game() -> None:
        calls.append("run_game")
        raise RuntimeError("game failed")

    monkeypatch.setattr(game, "run_game", fail_during_game)

    with pytest.raises(RuntimeError, match="game failed"):
        game.main()

    assert calls == ["init", "run_game", "quit"]
