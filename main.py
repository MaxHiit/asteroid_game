import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player

print("Starting Asteroids")
print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")

mid_width = SCREEN_WIDTH / 2
mid_height = SCREEN_HEIGHT / 2


def main():
    # Init pygame
    pygame.init()

    # Set game window screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # FPS
    clock = pygame.time.Clock()
    dt = 0

    # Init player in middle of the screen
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(mid_width, mid_height )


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

        # Draw player to the sceen
        for object in drawable:
            object.draw(screen)

        # Limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000
        updatable.update(dt)

        # Refresh screen ( call a the very last )
        pygame.display.flip()


if __name__ == "__main__":
    main()
