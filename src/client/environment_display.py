# Copyright 2025 SERNTEAM

"""
This component displays the layout any map/room given to it, along with the corresponding player position, 
NPCS, items, and enemies in the room
Created By: Tanner's very very very awesome brainpower and stuff
"""
import sys
import random
import pygame
from Map import Map  # For test script


class EnvironmentDisplay:
    """
        A component that can be used to display the player's environment. 
        See the Map class to see how these environments are structured.
    """

    def __init__(self, window_pos, width, height):
        """
            Parameters:
                window_pos - a tuple representing the position of the display window
                width - The desired width of the display window in pixels
                height - The desired height of the display window in pixels
        """
        self.WINDOW_POS = window_pos
        self.width = width
        self.height = height
        self.background_color = (0, 0, 0)
        self.path_color = (10, 10, 10)
        self.wall_color = (255, 255, 255)
        self.player_color = (255, 255, 255)
        self.door_color = (100, 100, 100)
        self.room_entrance_color = (0, 0, 0)
        self.surface = pygame.Surface((width, height))
        self.environment_surface = pygame.Surface((width, height))
        self.active = False

    def get_color_scheme(self):
        """
            Requests the LLM for the color scheme for the game based off the theme chosen
            THIS WILL BE COMPLETED AFTER THE LLM IS SETUP
        """
        print("Poop")

    def set_color_scheme(self, background_color, wall_color, path_color, player_color, room_entrance_color):
        """
            Sets the color scheme to whatever the parameters are. This will be used before the LLM color scheme is implemented

            Parameters:
                background_color - tuple representing the background color in (r, g, b) format
                wall_color - tuple representing the wall color in (r, g, b) format
                path_color - tuple representing the path's color in (r, g, b) format
                player_color - tuple representing the player's color in (r, g, b) format
                room_entrance_color - tuple representing the room entrance color in (r, g, b) format
        """
        self.background_color = background_color
        self.wall_color = wall_color
        self.path_color = path_color
        self.player_color = player_color
        self.room_entrance_color = room_entrance_color

    def run(self, screen, map):
        """
            Draws the game window on the screen as a Pygame Subsurface

            Parameters:
                screen - The PyGame screen to draw to (defined in main.py as screen)
                map - The two dimensional array representing whatever map/room the player is currently in
        """
        self.surface.fill(self.background_color)  # Color background
        self.environment_surface.fill(self.background_color)

        # Determine tile size based off the size of the map and the screen size
        tile_w = self.width / len(map[0])
        tile_h = self.width / len(map)
        tile_size = min(tile_w, tile_h)  # Use the smaller of the two to ensure the map fits in the screen
        map_size = tile_size * len(map[0])

        # Iterate through map array and draw it's elements
        x_pos = 0
        y_pos = 0
        player_pos = (0, 0)
        for row in list(zip(*map)):  # Tranpose map so that it aligns with movement
            for symbol in row:
                if symbol == "|||":  # Draw Wall
                    pygame.draw.rect(self.environment_surface, self.wall_color, (x_pos, y_pos, tile_size, tile_size))
                elif symbol == " X ":  # Draw Player
                    player_pos = (x_pos, y_pos)  # Used to center the screen around the player
                    pygame.draw.rect(self.environment_surface, self.player_color,
                                     (x_pos + tile_size // 4, y_pos, tile_size // 2, tile_size))
                elif symbol == " R ":  # Draw room entrance
                    pygame.draw.rect(self.environment_surface, self.room_entrance_color,
                                     (x_pos, y_pos, tile_size, tile_size))
                elif symbol == "   ":  # Draw path/ground
                    pygame.draw.rect(self.environment_surface, self.path_color, (x_pos, y_pos, tile_size, tile_size))
                elif symbol == "{;}":  # Draw Door
                    pygame.draw.rect(self.environment_surface, self.door_color, (x_pos, y_pos, tile_size, tile_size))
                # Todo: Elifs for npcs and items
                else:
                    print(f"ERROR: UNKNOWN SYMBOL '{symbol}'")
                x_pos += tile_size
            y_pos += tile_size
            x_pos = 0

        # Center the screen on the player's position
        map_pos = ((self.width // 2) - (map_size // 2) + (map_size // 2 - player_pos[0]) - (tile_size // 2),
                   (self.height // 2) - (map_size // 2) + (map_size // 2 - player_pos[1]) - (tile_size // 2))
        self.surface.blit(self.environment_surface, map_pos)

        screen.blit(self.surface, (self.WINDOW_POS))  # Combine environment UI with Pygame Screen

    def update(self, event):
        """
        Toggles the active state of the display when the mouse is clicked within the display window.
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            surface_rect = pygame.Rect(self.WINDOW_POS[0], self.WINDOW_POS[1], self.width, self.height)

            if surface_rect.collidepoint(pygame.mouse.get_pos()):
                self.active = not self.active
            else:
                self.active = False


# Test Script
test_map = Map(60)

if __name__ == "__main__":
    SCREEN_WIDTH = 1000
    SCREEN_HEIGHT = 563
    FPS = 30

    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Last Game")

    clock = pygame.time.Clock()
    delta_time = 0
    running = True
    in_room = False
    room = None

    test_display = EnvironmentDisplay((screen.get_width() / 2 - 250, 0), 500, 500)
    test_display.set_color_scheme((0, 0, 0), (181, 179, 179), (10, 10, 10), (255, 255, 255), (5, 255, 5))
    while running:
        # Handle PyGame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Update game logic here. You can also update game logic in the draw graphics section, but it might slow down the game
        test_display.update(event)

        if test_display.active:
            if not in_room:
                if test_map.update(pygame.key.get_pressed()):
                    in_room = True
                    room = test_map.get_room()
                    print("Room now entered")

            else:
                if room.update(pygame.key.get_pressed(), test_map):
                    in_room = False
                    print("Leaving Room")

        # Clear Screen
        screen.fill(WHITE)
        # Draw graphics here
        if in_room:
            test_display.run(screen, room.room_map)
        else:
            test_display.run(screen, test_map.main_map)

        # Update PyGame display
        pygame.display.flip()

        # Tick clock
        delta_time = clock.tick(
            FPS)  # Use delta time when calculating character movement, so the character moves independently of the fps

    # Quit the Pygame window when Pygame's quit event is called
    pygame.quit()
    sys.exit()
