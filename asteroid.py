import pygame
from circleshape import CircleShape
import random  # <-- NEW IMPORT
from constants import ASTEROID_MIN_RADIUS  # <-- NEW IMPORT

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    # --- ADD THIS NEW METHOD ---
    def split(self):
        """
        Splits the asteroid into two smaller asteroids
        or just disappears if it's too small.
        """
        # Always destroy the current asteroid
        self.kill()

        # If the asteroid is already the smallest size, do nothing else.
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Calculate the new radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        # Get a random angle for splitting
        angle = random.uniform(20, 50)
        
        # Create two new velocity vectors, faster than the parent
        speed_multiplier = 1.2
        v1 = self.velocity.rotate(angle) * speed_multiplier
        v2 = self.velocity.rotate(-angle) * speed_multiplier

        # Create the two new asteroids.
        # They will be auto-added to groups thanks to our setup!
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = v1

        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = v2