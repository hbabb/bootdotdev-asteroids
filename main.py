import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0.0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        player.update(dt)

        screen.fill("black")    # clear the screen
        player.draw(screen)     # re-render player
        pygame.display.flip()   # update the display

        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000
        # print(dt)


if __name__ == "__main__":
    main()
