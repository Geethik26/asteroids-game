import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Create sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Set containers to auto-add sprites to groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)

    # Instantiate initial game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # Main game loop
    while True:
        ## Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        ## Game World Update
        # This updates the player, shots, asteroids, and the spawner
        updatable.update(dt)

        ## Collision Detection
        # Check for player collision with asteroids
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                print("Game over!")
                return

        # Check for shot collision with asteroids
        for shot in shots:
            for asteroid in asteroids:
                if shot.collides_with(asteroid):
                    shot.kill()
                    asteroid.split()
                    # A shot can only hit one asteroid
                    break

        ## Drawing
        # Fill the background
        screen.fill("black")

        # Draw all visible sprites
        for sprite in drawable:
            sprite.draw(screen)

        # Update the display
        pygame.display.flip()

        # Control the frame rate and get delta time
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()