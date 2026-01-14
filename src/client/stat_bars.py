import pygame

pygame.init()

screen = pygame.display.set_mode((1000, 563))

class HealthBar:
    def __init__(self, x=30, y=30, size=100, max_health=100):
        self.x = x
        self.y = y
        self.size = size
        self.max_health = max_health
        self.current_health = max_health
        # Load the heart image with transparency
        self.heart_image = pygame.image.load("assets/heart.png").convert_alpha()
        self.heart_image = pygame.transform.scale(self.heart_image, (size, size))

        # Create a mask from the heart image to define the filled area
        self.heart_mask = pygame.mask.from_surface(self.heart_image)

    def update_health(self, new_health):
        """Update the current health value (clamped between 0 and max)."""
        self.current_health = max(0, min(new_health, self.max_health))

    def draw(self, screen):
        """Draws the heart-shaped health bar with proper filling."""
        health_percentage = self.current_health / self.max_health

        # Create a surface for the red fill
        fill_surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        fill_surface.fill((0, 0, 0, 0))  # Fully transparent initially

        # Apply the red color only inside the heart shape
        for y in range(self.size):
            if y / self.size > 1 - health_percentage:  # Fill bottom-up
                for x in range(self.size):
                    if self.heart_mask.get_at((x, y)):  # Check if inside the heart shape
                        fill_surface.set_at((x, y), (255, 0, 0, 255))  # Red fill

        # Draw the heart outline on top
        screen.blit(self.heart_image, (self.x, self.y))
        # Draw the filled heart first
        screen.blit(fill_surface, (self.x, self.y))


class DefenseBar:
    def __init__(self, x=30, y=130, size=100, max_def=100):
        self.x = x
        self.y = y
        self.size = size
        self.max_def = max_def
        self.current_def = max_def
        # Load the shield image with transparency
        self.shield_image = pygame.image.load("assets/shield.png").convert_alpha()
        self.shield_image = pygame.transform.scale(self.shield_image, (size, size))

        # Create a mask from the shield image to define the filled area
        self.shield_mask = pygame.mask.from_surface(self.shield_image)

    def update_def(self, new_def):
        """Update the current defense value (clamped between 0 and max)."""
        self.current_def = max(0, min(new_def, self.max_def))

    def draw(self, screen):
        """Draws the shield-shaped defense bar with proper filling."""
        def_percentage = self.current_def / self.max_def

        # Create a surface for the fill
        fill_surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        fill_surface.fill((0, 0, 0, 0))  # Fully transparent initially

        # Apply the color only inside the shape
        for y in range(self.size):
            if y / self.size > 1 - def_percentage:  # Fill bottom-up
                for x in range(self.size):
                    if self.shield_mask.get_at((x, y)):  # Check if inside the shape
                        fill_surface.set_at((x, y), (0, 255, 0, 255))  # Green fill

        # Draw the shield outline on top
        screen.blit(self.shield_image, (self.x, self.y))
        # Draw the filled shield first
        screen.blit(fill_surface, (self.x, self.y))
