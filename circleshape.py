import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # sub-classes must override
        pass

    def update(self, dt):
        # sub-classes must override
        pass

    # --- ADD THIS NEW METHOD ---
    def collides_with(self, other_sprite):
        """Checks if this sprite collides with another."""
        # Calculate the distance between the centers of the two circles
        distance = self.position.distance_to(other_sprite.position)
        # Check if the distance is less than the sum of their radii
        return distance <= self.radius + other_sprite.radius