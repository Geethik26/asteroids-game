import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y):
        # Call the parent class (CircleShape) constructor
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        # Draw the shot as a small, white, filled circle
        pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt):
        # Move the shot in a straight line based on its velocity
        # self.velocity is set by the Player when spawned
        self.position += self.velocity * dt