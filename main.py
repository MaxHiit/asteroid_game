import pygame
import sys

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot

print("Starting Asteroids")
print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")

mid_width = SCREEN_WIDTH / 2
mid_height = SCREEN_HEIGHT / 2


def main():
    # Init pygame
    pygame.init()

    # Create GUI window as `screen` object
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # FPS
    clock = pygame.time.Clock()
    dt = 0

    # Setup groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Set groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    # Spawn player
    player = Player(mid_width, mid_height)

    asteroid_field = AsteroidField()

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

        # limit the framerate to a maximum of 60FPS
        # this also returns the delta-time that has passed since the last
        # time Clock.tick() has been called
        # The argument to `tick` is the intended framerate in FPS
        dt = clock.tick(60) / 1000
        updatable.update(dt)

        # Determine if asteroids hit player
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Determine if asteroids hit player
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        # Draw the surface to the actual display
        pygame.display.flip()


if __name__ == "__main__":
    main()
