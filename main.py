import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state

print("Starting Asteroids")
print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")


def main():
    # Init pygame
    pygame.init()

    # Set game window screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # FPS
    clock = pygame.time.Clock()
    dt = 0

    # Game loop
    while True:
        # Log debugger
        log_state()

        # Make close window button work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Display screen
        screen.fill("black")

        # Refresh screen ( call a the very last )
        pygame.display.flip()

        # Clock / delta time
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
