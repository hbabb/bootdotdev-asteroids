import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def resolve_collisions(
    player: Player,
    asteroids: pygame.sprite.Group,
    shots: pygame.sprite.Group,
) -> bool:
    """Resolve one frame of collisions and report whether the player was hit."""
    for asteroid in asteroids:
        if asteroid.collides_with(player):
            log_event("player_hit")
            return True

        for shot in shots:
            if asteroid.collides_with(shot):
                log_event("asteroid_shot")
                asteroid.split()
                shot.kill()
                # A killed asteroid must not process another shot this frame.
                break

    return False


def main() -> None:
    """Initialize Pygame, run one session, and always release its resources."""
    pygame.init()
    try:
        run_game()
    finally:
        pygame.quit()


def run_game() -> None:
    """Run frames until the window closes or the player is hit."""
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Concrete sprites join these shared groups when they are constructed.
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable
    Shot.containers = (updatable, drawable, shots)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    AsteroidField()

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        if resolve_collisions(player, asteroids, shots):
            print("Game over!")
            return

        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

        # Convert Pygame's millisecond frame time to seconds for movement.
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
