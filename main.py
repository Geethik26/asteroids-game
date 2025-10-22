import pygame
from constants import *

def main():
    # Initialize all imported pygame modules
    pygame.init()

    # Create the display surface (the window)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # The main game loop
    while True:
        # --- Event Handling ---
        # Check for all user events
        for event in pygame.event.get():
            # If the user clicks the window's close button
            if event.type == pygame.QUIT:
                return  # Exit the main function, ending the game

        # --- Drawing ---
        # Fill the entire screen with black
        screen.fill("black")

        # --- Update Display ---
        # Update the full display surface to the screen
        pygame.display.flip()

if __name__ == "__main__":
    main()