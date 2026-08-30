# AGENTS.md

## Scope

These instructions apply to the entire repository.

## Project intent

Maintain a small, readable Pygame implementation of Asteroids. Correct gameplay and predictable lifecycle behavior take priority over architectural novelty. Keep the flat module layout unless the project grows enough to justify a package boundary.

Do not introduce an event bus, dependency-injection framework, ECS, global service container, or large `Game` class for behavior that is already clear in a small function or sprite class.

## Environment and commands

The project requires Python 3.13 or newer and uses uv for dependency management.

```bash
uv sync --dev
uv run python main.py
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

Use `uv run ruff format .` to apply formatting. After gameplay changes, run the actual game in addition to automated checks.

## Architecture

- `main.py` owns Pygame initialization, shutdown, sprite-group wiring, the frame loop, and frame-level collision resolution.
- `circle_shape.py` provides shared circular collision and boundary geometry.
- `player.py`, `shot.py`, and `asteroid.py` own behavior specific to their sprites.
- `asteroid_field.py` owns the randomized spawn schedule.
- `constants.py` is the single source for game dimensions, radii, speeds, and timing values.
- `tests/` contains deterministic behavioral and regression tests.

Prefer extracting a small pure or narrowly stateful function over moving the full game loop into a controller object.

## Gameplay invariants

Preserve these contracts unless the user explicitly changes the game design:

- Collision occurs when center distance is less than or equal to the sum of radii.
- Movement uses elapsed seconds, not frame counts or milliseconds.
- Player shots respect `PLAYER_SHOOT_COOLDOWN_SECONDS`.
- A minimum-size asteroid dies without producing children.
- A larger asteroid creates exactly two children at the parent position.
- Each child radius decreases by `ASTEROID_MIN_RADIUS`.
- Split children rotate in opposite directions and move at 1.2 times the parent speed.
- One asteroid can process at most one projectile hit per frame.
- Shots are removed after leaving the screen.
- Asteroids are removed only after passing the outer spawn margin; inbound edge spawns must survive.
- Spawn timing includes the exact interval boundary, preserves overshoot, and catches up after long frames.
- Every exit path eventually calls `pygame.quit()`.

## Coding conventions

- Follow Python 3.13 syntax and standard snake_case module naming.
- Add type annotations to function parameters, return values, and state whose inferred type is not obvious.
- Use docstrings for modules, classes, public behavior, and non-obvious lifecycle rules.
- Comments must explain intent, invariants, or ordering constraints. Do not narrate obvious statements.
- Use explicit imports; never add wildcard imports.
- Keep constants in `constants.py` instead of scattering gameplay literals.
- Avoid hidden disk I/O, stack inspection, global telemetry, and import-time side effects.
- Do not suppress exceptions merely to keep the game running. Fix the ownership or lifecycle problem.

## Testing conventions

Tests must defend observable behavior and plausible regressions.

- Use pytest and the fresh sprite groups from `tests/conftest.py`.
- Reset class-level sprite containers between tests.
- Patch module-level randomness for deterministic asteroid split and spawn assertions.
- Keep tests headless; do not assert rendered pixels.
- Use `pytest.approx` for rotated vectors and accumulated floating-point time.
- Add a regression test before or with every gameplay bug fix.
- Run focused tests while editing, then the complete suite before presenting a commit.
- Run Ruff checks and formatting verification before presenting a commit.
- Gameplay changes also require an actual game smoke test.

## Documentation expectations

Update `README.md` when controls, setup commands, gameplay rules, architecture, or verification commands change. Keep examples executable against the current repository.

Do not add changelogs, design documents, or generated reports unless explicitly requested.

## Git workflow

- Start work from a clean tree on a typed branch such as `feat/<topic>`, `fix/<topic>`, `refactor/<topic>`, `test/<topic>`, `docs/<topic>`, or `chore/<topic>`.
- Use Conventional Commits, for example `fix: prevent duplicate asteroid splits`.
- Keep commits behavior-focused and stage only files belonging to that commit.
- Inspect staged and unstaged changes before every commit.
- Before creating any commit, show the proposed message, staged scope, and verification evidence to the user. Wait for explicit approval.
- Do not amend, rebase, force-push, or delete unrelated work without explicit user direction.
- Do not push unless the user requests it.

## GitHub authentication

GitHub operations use the 1Password SSH agent. Before every user-requested push:

1. Run `1password --lock` to clear cached SSH authorization.
2. Start the push interactively.
3. Wait for the user to approve the 1Password prompt.
4. Never override `core.sshCommand`, switch the remote to HTTPS, use a different SSH key, pass `--no-verify`, or otherwise bypass the approval flow.

A successful push alone is not evidence that fresh approval occurred. Report the approval-gated command and its result separately.
