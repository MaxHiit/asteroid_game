import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Init pygame
    pygame.init()

    # Ste game window screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Game loop
    while True:
        # Log debugger
        log_state()

        # MAke close window button work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Display screen
        screen.fill("black")

        # Refresh screen ( call a the very last )
        pygame.display.flip()


if __name__ == "__main__":
    main()
