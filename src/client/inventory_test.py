import pygame
import random
from stat_bars import HealthBar, DefenseBar
from inventory import Inventory


pygame.init()

screen = pygame.display.set_mode((1000, 563))

# these are the images that get shown as items, different color circle for each item
items = [pygame.Surface((50, 50), pygame.SRCALPHA) for x in range(4)]
pygame.draw.circle(items[0], (255, 0, 0), (25, 25), 25)
pygame.draw.circle(items[1], (0, 255, 0), (25, 25), 25)
pygame.draw.circle(items[2], (255, 255, 0), (25, 25), 25)
pygame.draw.circle(items[3], (0, 0, 255), (25, 25), 25)

font = pygame.font.Font(pygame.font.match_font("calibri"), 26)

# placeholder class for a item, just holds the surface and can resize it
class Item:
    def __init__(self, id):
        self.id = id
        self.surface = items[id]

    def resize(self, size):
        return pygame.transform.scale(self.surface, (size, size))


player_inventory = Inventory()
player_health = HealthBar()
player_def = DefenseBar()

# what the player is holding
selected = None

running = True
while running:
    # draw the screen
    screen.fill((255, 255, 255))
    player_inventory.draw(screen)
    player_health.draw(screen)
    player_def.draw(screen)

    mousex, mousey = pygame.mouse.get_pos()

    # if holding something, draw it next to mouse
    if selected:
        screen.blit(selected[0].resize(30), (mousex, mousey))
        obj = font.render(str(selected[1]), True, (0, 0, 0))
        screen.blit(obj, (mousex + 15, mousey + 15))

    pygame.display.update()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
            pygame.quit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            # if right-clicked, get a random item
            if e.button == 3:
                selected = [Item(random.randint(0, 3)), 1]
            # if left-clicked and player is holding item, put item in slot
            elif e.button == 1:
                pos = player_inventory.Get_pos()
                if player_inventory.In_grid(pos[0], pos[1]):
                    if selected:
                        selected = player_inventory.Add(selected, pos)
                    elif player_inventory.items[pos[0]][pos[1]]:
                        selected = player_inventory.items[pos[0]][pos[1]]
                        player_inventory.items[pos[0]][pos[1]] = None
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_1:  # Press '1' to add 5 health
                player_health.update_health(player_health.current_health + 5)
            elif e.key == pygame.K_2:  # Press '2' to reduce 5 health
                player_health.update_health(player_health.current_health - 5)
            elif e.key == pygame.K_3:  # Press '3' to add 5 defense
                player_def.update_def(player_def.current_def + 5)
            elif e.key == pygame.K_4:  # Press '4' to reduce 5 defense
                player_def.update_def(player_def.current_def - 5)
