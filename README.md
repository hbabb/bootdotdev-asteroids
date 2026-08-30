# Asteroids

A compact implementation of the classic Asteroids arcade game built with Python and Pygame. The project began as the [Boot.dev Asteroids course project](https://www.boot.dev/courses/build-asteroids-python) and now includes deterministic gameplay tests, bounded sprite lifecycles, and a cleaned-up module structure.

## Features

- Frame-rate-independent player movement and rotation
- Cooldown-limited projectile firing
- Random asteroid spawning from all four screen edges
- Circular collision detection, including exact tangency
- Large asteroids splitting into two smaller, faster asteroids
- Automatic removal of projectiles and asteroids outside the play area
- Deterministic cleanup of Pygame resources on exit

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- A graphical desktop capable of opening a Pygame window

The exact Pygame version and development tools are pinned through `pyproject.toml` and `uv.lock`.

## Installation

```bash
git clone https://github.com/hbabb/bootdotdev-asteroids.git
cd bootdotdev-asteroids
uv sync
```

If you use [mise](https://mise.jdx.dev/), the included `mise.toml` selects Python 3.13.

## Running the game

```bash
uv run python main.py
```

The game opens at 1280 × 720 and runs at a maximum of 60 frames per second.

## Controls

| Key | Action |
| --- | --- |
| `W` | Move forward |
| `S` | Move backward |
| `A` | Rotate left |
| `D` | Rotate right |
| `Space` | Fire |
| Window close button | Quit |

The game ends when the player collides with an asteroid.

## Gameplay rules

- Asteroids enter from a random screen edge with randomized speed, direction, and size.
- A projectile destroys a minimum-size asteroid.
- Larger asteroids split into two children, each one size smaller.
- Split children rotate away from the parent trajectory and move at 1.2 times the parent speed.
- Only the first projectile to hit an asteroid during a frame is consumed; a destroyed asteroid cannot split twice.

## Development

Install the development dependency group:

```bash
uv sync --dev
```

Run the complete test suite:

```bash
uv run pytest
```

Run static checks and verify formatting:

```bash
uv run ruff check .
uv run ruff format --check .
```

Apply formatting when needed:

```bash
uv run ruff format .
```

After automated checks, launch the actual game and exercise movement, shooting, splitting, game-over, and window-close behavior.

## Test coverage

The tests run without opening a game window and cover:

- Circle overlap, tangency, and separation
- Asteroid movement and splitting
- Player movement, rotation, shooting direction, and cooldown
- Asteroid spawn state, exact timer boundaries, and timer overshoot
- Projectile and asteroid off-screen lifecycle rules
- Player, projectile, and asteroid collision resolution
- Protection against duplicate asteroid splits
- Guaranteed Pygame shutdown during failures

Pygame sprite containers are class-level configuration, so every test receives fresh groups through `tests/conftest.py`.

## Project structure

| Path | Responsibility |
| --- | --- |
| `main.py` | Pygame lifecycle, sprite groups, frame loop, and collision resolution |
| `circle_shape.py` | Shared circular collision and boundary geometry |
| `player.py` | Player input, movement, rendering, and shooting |
| `shot.py` | Projectile movement, rendering, and cleanup |
| `asteroid.py` | Asteroid movement, rendering, cleanup, and splitting |
| `asteroid_field.py` | Timed random asteroid spawning |
| `constants.py` | Display, movement, size, and timing configuration |
| `tests/` | Deterministic gameplay and lifecycle tests |
| `AGENTS.md` | Repository rules for automated coding agents |

The flat module layout is intentional. The project is small enough that a package hierarchy, event bus, dependency-injection framework, ECS, or large game-controller class would add complexity without improving the design.

## Design notes

- All movement uses `dt` in seconds, derived from Pygame's millisecond frame clock.
- Circular collision uses center distance less than or equal to the sum of radii, so tangent circles collide.
- Asteroid spawning preserves timer overshoot and catches up if a frame spans multiple spawn intervals.
- Asteroids use the maximum spawn radius as their outer cleanup margin so inbound asteroids are not destroyed at creation.
- `main()` owns Pygame initialization and guarantees `pygame.quit()` through `try/finally`.

## Acknowledgments

Built from the guided Asteroids project in the [Boot.dev](https://www.boot.dev/) Python curriculum and extended with reliability fixes, tests, documentation, and repository cleanup.
