import sys
import pygame
import random
import time
from environment_display import EnvironmentDisplay
from Map import Map  # Assuming you have the Map class
from stat_bars import HealthBar, DefenseBar
from inventory import Inventory

# Import the chat system classes
class MessageLog:
    def __init__(self, x, y, w, h, font_size=16):
        self.rect = pygame.Rect(x, y, w, h)
        self.messages = []  # List to store all messages
        self.font_size = font_size
        self.font = pygame.font.SysFont("Courier", font_size, bold=True)
        self.padding = 12
        self.scroll_position = 0  # Current scroll position (0 = newest messages visible)
        self.background_color = (0, 0, 0)
        self.message_colors = (0, 0, 0)
        self.text_color = (255, 255, 255)

        # Text timer initialization
        self.clock = pygame.time.Clock()
        self.delta_time = 0
        self.last_change_time = time.time()
        self.change_interval = 1.5

        # Calculate visible lines
        self.line_height = self.font_size + 15  # Increase from +5 to +15 for more spacing
        self.visible_lines = (self.rect.height - 2 * self.padding) // self.line_height

        self.messages_to_display = []

    def add_message(self, text, sender='user'):
        """Add a new message to the log"""
        self.messages.append({
            'text': text,
            'sender': sender,
        })
        # Reset scroll to show newest messages
        self.scroll_position = 0

    def handle_event(self, event):
        """Handle scrolling events"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if event.button == 4:  # Scroll up
                    self.scroll_position = min(len(self.messages), self.scroll_position + 1)
                elif event.button == 5:  # Scroll down
                    self.scroll_position = max(0, self.scroll_position - 1)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.scroll_position = min(len(self.messages), self.scroll_position + 1)
            elif event.key == pygame.K_DOWN:
                self.scroll_position = max(0, self.scroll_position - 1)

    def draw(self, screen):
        """Draw the message log with scrolling"""
        # Draw background
        pygame.draw.rect(screen, self.background_color, self.rect)
        pygame.draw.rect(screen, (100, 100, 100), self.rect, 2)

        # Calculate which messages to display based on scroll position
        start_index = max(0, len(self.messages) - self.visible_lines - self.scroll_position)
        end_index = min(len(self.messages), start_index + self.visible_lines)
        visible_messages = self.messages[start_index:end_index]

        # Draw each visible message
        y_offset = self.rect.y + self.padding
        # In the draw method of MessageLog class
        for msg in visible_messages:
            message_text = f"{msg['text']}"

            bubble_color = self.message_colors

            # Wrap text if needed
            max_width = self.rect.width - 2 * self.padding
            wrapped_text = self.wrap_text(message_text, max_width)

            for line in wrapped_text:
                # Draw message bubble
                text_surface = self.font.render(line, True, self.text_color)
                text_rect = text_surface.get_rect()

                bubble_rect = pygame.Rect(
                    self.rect.x + self.padding - 5,
                    y_offset - 5,
                    text_rect.width + 10,
                    text_rect.height + 10
                )

                # Align messages based on sender
                if msg['sender'] == 'user':  # Changed 'input' to 'msg'
                    bubble_rect.right = self.rect.right - self.padding

                # Draw bubble and text
                pygame.draw.rect(screen, bubble_color, bubble_rect, border_radius=10)

                # Position text inside bubble
                text_rect.center = bubble_rect.center
                screen.blit(text_surface, text_rect)

                y_offset += self.line_height

    def wrap_text(self, text, max_width):
        """Wrap text to fit within the given width"""
        words = text.split(' ')
        lines = []
        current_line = []

        for word in words:
            test_line = ' '.join(current_line + [word])
            test_width = self.font.size(test_line)[0]

            if test_width <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    # Word is too long for a single line
                    lines.append(word)
                    current_line = []

        if current_line:
            lines.append(' '.join(current_line))

        return lines


class InputTextBox:
    def __init__(self, x, y, w, h, font_size=16):
        self.rect = pygame.Rect(x, y, w, h)
        self.color_inactive = pygame.Color('gray')
        self.color_active = pygame.Color('dodgerblue')
        self.color = self.color_inactive
        self.font_size = font_size
        self.font = pygame.font.SysFont("Courier", font_size, bold=True)
        self.text = ""
        self.left_index = 0
        self.cursor_position = 0
        self.active = False
        self.submitted_text = None
        self.padding = 11

        import math
        # Calculate the maximum number of characters that can fit in the box
        self.max_chars_visible = (self.rect.width - 2 * self.padding) // math.floor(self.font.size('m')[0] // 1.2)

        # Cursor settings
        self.cursor_visible = True
        self.last_cursor_toggle = time.time()

    def handle_event(self, event):
        # If box is clicked the activate, else deactivate
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False
            self.color = self.color_active if self.active else self.color_inactive

        # Handle keys when box is active
        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                if self.text.strip():  # Only submit if there's actual text
                    self.submitted_text = self.text
                    self.text = ""
                    self.cursor_position = 0
                    self.left_index = 0

            elif event.key == pygame.K_BACKSPACE:
                if self.cursor_position > 0:
                    self.text = self.text[:self.cursor_position - 1] + self.text[self.cursor_position:]
                    self.cursor_position -= 1
                    if self.cursor_position < self.left_index:
                        self.left_index = max(0, self.cursor_position)

            elif event.key == pygame.K_RIGHT:
                if self.cursor_position < len(self.text):
                    self.cursor_position += 1
                    if self.cursor_position >= self.left_index + self.max_chars_visible:
                        self.left_index = self.cursor_position - self.max_chars_visible + 1

            elif event.key == pygame.K_LEFT:
                if self.cursor_position > 0:
                    self.cursor_position -= 1
                    if self.cursor_position < self.left_index:
                        self.left_index = max(0, self.cursor_position)
            else:
                self.text = self.text[:self.cursor_position] + event.unicode + self.text[self.cursor_position:]
                self.cursor_position += 1
                if self.cursor_position >= self.left_index + self.max_chars_visible + 1:
                    self.left_index += 1

    def draw(self, screen):
        if self.active:
            if time.time() - self.last_cursor_toggle > 0.45:
                self.cursor_visible = not self.cursor_visible
                self.last_cursor_toggle = time.time()

        # Draw the text box and border
        pygame.draw.rect(screen, self.color, self.rect, 4)
        pygame.draw.rect(screen, (0, 0, 0),
                         (self.rect.x + 1, self.rect.y + 1, self.rect.width - 2, self.rect.height - 2), 0)

        # Get visible text and draw it to screen
        visible_text = self.text[self.left_index:self.left_index + self.max_chars_visible]
        text_surface = self.font.render(visible_text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(topleft=(self.rect.x + self.padding, self.rect.y + self.padding))
        screen.blit(text_surface, text_rect)

        # Draw the cursor in text box
        if self.active and self.cursor_visible:
            cursor_x = text_rect.x + self.font.size(self.text[self.left_index:self.cursor_position])[0]
            cursor_y = text_rect.y + 5
            pygame.draw.line(screen, (255, 255, 255), (cursor_x, cursor_y), (cursor_x, cursor_y + self.font_size / 1.3),
                             2)

    def get_submit(self):
        import re
        if self.submitted_text is not None:
            text = re.sub(r'[#%"\'\][}{()<>;:@&*^$`~\\|/=.+\-_]', '', self.submitted_text)
            self.submitted_text = None
            return text
        return None


class ChatSystem:
    def __init__(self, x, y, w, h, font_size=16):
        # Main chat container
        self.rect = pygame.Rect(x, y, w, h)

        # Message display area (top part)
        message_height = h * 0.8
        self.message_log = MessageLog(x, y, w, message_height, font_size)

        # Input box (bottom part)
        input_y = y + message_height + 5
        input_height = h * 0.15
        self.input_box = InputTextBox(x, input_y, w, input_height, font_size)

        # Add a welcome message
        self.message_log.add_message("Welcome to the chat system!", "system")

    def handle_event(self, event):
        """Handle events for both components"""
        self.message_log.handle_event(event)
        self.input_box.handle_event(event)

        # Check for submitted text
        submitted_text = self.input_box.get_submit()
        if submitted_text:
            # Add user message
            self.message_log.add_message(submitted_text, "user")

            # You could add a response here based on the game state
            # For example, if the player is in battle:
            # self.message_log.add_message("Enemy is attacking!", "system")

    def draw(self, screen):
        """Draw both components"""
        self.message_log.draw(screen)
        self.input_box.draw(screen)


# Game Window Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 563
FPS = 30

# Setup Color Constants
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (169, 169, 169)
LIGHTGRAY = (105, 105, 105)

pygame.init()

# Setup Display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Last Game")

# Setup Clock Speed
clock = pygame.time.Clock()
delta_time = 0
running = True
last_change_time = time.time()
change_interval = 1  # Used to control character switching interval
inBattle = False  # Flag to control battle state
in_room = False  # To check if in room
room = None

# Create two EnvironmentDisplay instances - one permanent and one for non-battle mode
permanent_map = EnvironmentDisplay((screen.get_width() / 1.7 + 200, 20), 200, 200)
battle_map = EnvironmentDisplay((SCREEN_WIDTH / 2 - 125, 20), 300, 300)  # Position this where you want the second map

# Set up the color schemes (you could make them different if you want)
permanent_map.set_color_scheme(
    (0, 0, 0), (181, 179, 179), (10, 10, 10), (255, 255, 255), (5, 255, 5))
battle_map.set_color_scheme(
    (0, 0, 0), (181, 179, 179), (10, 10, 10), (255, 255, 255), (5, 255, 5))

# Create chat system at the bottom of the screen
chat_system = ChatSystem(SCREEN_WIDTH/4 + 50, SCREEN_HEIGHT/2 + 50, 450, 200, 16)

# Battle Variables
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

# Character and Enemy Images
character1 = pygame.image.load('Images/Character/main_1.png')
character2 = pygame.image.load('Images/Character/main_2.png')
inventoryCharacter = pygame.image.load('Images/Character/inventory_character.png')
enemy1 = pygame.image.load('Images/Enemy/Enemy_1.png')
enemy2 = pygame.image.load('Images/Enemy/Enemy_2.png')

# Scale images to appropriate sizes
character1 = pygame.transform.scale(character1, (200, 200))
character2 = pygame.transform.scale(character2, (200, 200))
inventoryCharacter = pygame.transform.scale(inventoryCharacter, (200, 200))
enemy1 = pygame.transform.scale(enemy1, (200, 200))
enemy2 = pygame.transform.scale(enemy2, (200, 200))

# Set images positions
char1Image = character1.get_rect(center=(SCREEN_WIDTH / 3 + 50, SCREEN_HEIGHT / 3))
char2Image = character2.get_rect(center=(SCREEN_WIDTH / 3 + 50, SCREEN_HEIGHT / 3))
inventoryCharImage = inventoryCharacter.get_rect(center=(SCREEN_WIDTH / 4.23, SCREEN_HEIGHT / 4))
enemy1Image = enemy1.get_rect(center=(SCREEN_WIDTH / 2 + 150, SCREEN_HEIGHT / 3))
enemy2Image = enemy2.get_rect(center=(SCREEN_WIDTH / 2 + 150, SCREEN_HEIGHT / 3 - 20))

currImage = character1
currImage2 = enemy1

# Inventory and Stats Setup
player_inventory = Inventory()
player_health = HealthBar()
player_def = DefenseBar()

# These are the images that get shown as items, different color circle for each item
items = [pygame.Surface((50, 50), pygame.SRCALPHA) for x in range(4)]
pygame.draw.circle(items[0], (255, 0, 0), (25, 25), 25)
pygame.draw.circle(items[1], (0, 255, 0), (25, 25), 25)
pygame.draw.circle(items[2], (255, 255, 0), (25, 25), 25)
pygame.draw.circle(items[3], (0, 0, 255), (25, 25), 25)

font = pygame.font.Font(pygame.font.match_font("calibri"), 26)


# Placeholder class for an item, just holds the surface and can resize it
class Item:
    def __init__(self, id):
        self.id = id
        self.surface = items[id]

    def resize(self, size):
        return pygame.transform.scale(self.surface, (size, size))


# What the player is holding
selected = None


# Map Generation
def generate_map():
    user_input_a = input("Enter a: ")  # e.g., '5'
    user_input_b = input("Enter b: ")  # e.g., '10'

    print(f"You entered: {user_input_a}, {user_input_b}")

    try:
        a = int(user_input_a)
        b = int(user_input_b)
        map_size = random.randint(a, b)

        # Create Map instance
        test_map = Map(map_size)
        return test_map
    except ValueError:
        print("Invalid input, please enter integers.")
        return None


# Initial map generation
test_map = generate_map()


def setup_battle():
    global last_change_time, currImage, currImage2, character1, character2, enemy1, enemy2, char1Image, enemy1Image

    fontTTPR = pygame.font.Font('Fonts/ToThePointRegular.ttf', 70)
    textBattle = fontTTPR.render("Battle", True, 'WHITE')
    BattleRect = textBattle.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 10))

    current_time = time.time()
    if current_time - last_change_time >= change_interval:
        if currImage == character1 and currImage2 == enemy1:
            currImage = character2
            currImage2 = enemy2
        else:
            currImage = character1
            currImage2 = enemy1
        last_change_time = current_time

    screen.blit(currImage, char1Image)
    screen.blit(currImage2, enemy1Image)
    screen.blit(textBattle, BattleRect)


def main():
    global running, inBattle, selected, in_room, room

    if not test_map:
        print("Failed to generate map. Exiting game.")
        pygame.quit()
        sys.exit()

    # Add initial game messages
    chat_system.message_log.add_message("Game started. Use awsd keys to move.", "system")
    chat_system.message_log.add_message("Press 5 to toggle battle mode.", "system")
    chat_system.message_log.add_message("Press 1-4 to manage health and defense.", "system")

    while running:
        # Handle PyGame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_5:
                    inBattle = not inBattle  # Toggle battle state
                    # Add message to chat when battle state changes
                    if inBattle:
                        chat_system.message_log.add_message("Entering battle mode!", "system")
                    else:
                        chat_system.message_log.add_message("Exiting battle mode.", "system")

                if event.key == pygame.K_1:  # Press '1' to add 5 health
                    player_health.update_health(player_health.current_health + 5)
                    chat_system.message_log.add_message("Health increased by 5", "system")
                elif event.key == pygame.K_2:  # Press '2' to reduce 5 health
                    player_health.update_health(player_health.current_health - 5)
                    chat_system.message_log.add_message("Health decreased by 5", "system")
                elif event.key == pygame.K_3:  # Press '3' to add 5 defense
                    player_def.update_def(player_def.current_def + 5)
                    chat_system.message_log.add_message("Defense increased by 5", "system")
                elif event.key == pygame.K_4:  # Press '4' to reduce 5 defense
                    player_def.update_def(player_def.current_def - 5)
                    chat_system.message_log.add_message("Defense decreased by 5", "system")
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # if right-clicked, get a random item
                if event.button == 3:
                    selected = [Item(random.randint(0, 3)), 1]
                    chat_system.message_log.add_message("You found an item!", "system")
                # if left-clicked and player is holding item, put item in slot
                elif event.button == 1:
                    pos = player_inventory.Get_pos()
                    if player_inventory.In_grid(pos[0], pos[1]):
                        if selected:
                            selected = player_inventory.Add(selected, pos)
                            chat_system.message_log.add_message("Item added to inventory", "system")
                        elif player_inventory.items[pos[0]][pos[1]]:
                            selected = player_inventory.items[pos[0]][pos[1]]
                            player_inventory.items[pos[0]][pos[1]] = None
                            chat_system.message_log.add_message("Item picked up from inventory", "system")

            # Pass events to chat system
            chat_system.handle_event(event)

        # Clear Screen
        screen.fill(GRAY)

        # Always draw the permanent map
        permanent_map.run(screen, test_map.main_map)

        # Draw inventory and stat bars
        player_inventory.draw(screen)
        player_health.draw(screen)
        player_def.draw(screen)
        screen.blit(inventoryCharacter, inventoryCharImage)

        # Draw chat system
        chat_system.draw(screen)

        # If holding something, draw it next to mouse
        mousex, mousey = pygame.mouse.get_pos()
        if selected:
            screen.blit(selected[0].resize(30), (mousex, mousey))
            obj = font.render(str(selected[1]), True, (0, 0, 0))
            screen.blit(obj, (mousex + 15, mousey + 15))

        if inBattle:
            # If we're in battle, don't draw the second map but show battle UI
            screen.fill('LIGHTGRAY', (SCREEN_WIDTH / 4 + 40, 35, SCREEN_WIDTH / 2.11, SCREEN_HEIGHT / 2 - 20))
            setup_battle()  # Call battle setup when in battle state
        else:
            # Handle room transitions and map drawing
            if not in_room:
                # Update the map and check for room entry
                if test_map.update(pygame.key.get_pressed()):
                    in_room = True
                    room = test_map.get_room()
                    chat_system.message_log.add_message("You entered a room.", "system")
                # Draw the main map when not in a room
                battle_map.run(screen, test_map.main_map)
            else:
                # Update the room and check for exit
                if room.update(pygame.key.get_pressed(), test_map):
                    in_room = False
                    chat_system.message_log.add_message("You left the room.", "system")
                # Draw the room map when in a room
                battle_map.run(screen, room.room_map)

        # Update PyGame display
        pygame.display.flip()

        # Tick clock (controls frame rate)
        delta_time = clock.tick(FPS)  # Use delta_time to keep movement independent of FPS

    # Quit the Pygame window when the quit event is triggered
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()