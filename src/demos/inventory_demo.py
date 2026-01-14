#!/usr/bin/env python3

# Copyright 2025 SERNTEAM.

"""
This is a simple demo of the inventory and health bar systems, complete with UI functionality.
"""

import os
import random
import sys

import pygame

#pylint: disable=import-error, no-name-in-module, wrong-import-position
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from client.inventory import Inventory
from client.items import Item
from client.stat_bars import HealthBar, DefenseBar
#pylint: enable=import-error, no-name-in-module, wrong-import-position


#pylint: disable=no-member
pygame.init()

SCREEN = pygame.display.set_mode((1000, 563))

# these are the images that get shown as items, different color circle for each item
ITEM_SURFACES = [pygame.Surface((50, 50), pygame.SRCALPHA) for _ in range(4)]
pygame.draw.circle(ITEM_SURFACES[0], (255, 0, 0), (25, 25), 25)
pygame.draw.circle(ITEM_SURFACES[1], (0, 255, 0), (25, 25), 25)
pygame.draw.circle(ITEM_SURFACES[2], (255, 255, 0), (25, 25), 25)
pygame.draw.circle(ITEM_SURFACES[3], (0, 0, 255), (25, 25), 25)

FONT = pygame.font.Font(pygame.font.match_font("calibri"), 26)

INVENTORY = Inventory((4, 4), position=(50, 300), slot_size=50, border_size=5)
PLAYER_HEALTH = HealthBar()
PLAYER_DEFENCE = DefenseBar()

# what the player is holding
holding_item: Inventory.Slot | None = None

while True:
    # draw the screen
    SCREEN.fill((255, 255, 255))
    INVENTORY.draw(SCREEN)
    PLAYER_HEALTH.draw(SCREEN)
    PLAYER_DEFENCE.draw(SCREEN)

    mouse_x, mouse_y = pygame.mouse.get_pos()

    # if holding something, draw it next to mouse
    if holding_item is not None:
        SCREEN.blit(holding_item.item.get_resized(30), (mouse_x, mouse_y))
        if holding_item.item.stackable:
            item_count = FONT.render(str(holding_item.quantity), True, (0, 0, 0))
            SCREEN.blit(item_count, (mouse_x + 15, mouse_y + 15))

    pygame.display.update()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit(0)
        if e.type == pygame.MOUSEBUTTONDOWN:
            # if right-clicked, get a random item
            if e.button == 3:
                item_type = random.randint(0, len(ITEM_SURFACES) - 1)
                holding_item = Inventory.Slot(Item(f"Test Item {item_type}",
                                                   surface=ITEM_SURFACES[item_type],
                                                   stackable=item_type != 0),
                                              inventory_pos=None)
            # if left-clicked and player is holding item, put item in slot
            elif e.button == 1:
                mouse_inv_pos = INVENTORY.get_mouse_inventory_pos()
                if INVENTORY.is_in_bounds(mouse_inv_pos):
                    holding_item = INVENTORY.insert_item(holding_item, mouse_inv_pos)
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_1:  # Press '1' to add 5 health
                PLAYER_HEALTH.update_health(PLAYER_HEALTH.current_health + 5)
            elif e.key == pygame.K_2:  # Press '2' to reduce 5 health
                PLAYER_HEALTH.update_health(PLAYER_HEALTH.current_health - 5)
            elif e.key == pygame.K_3:  # Press '3' to add 5 defense
                PLAYER_DEFENCE.update_def(PLAYER_DEFENCE.current_def + 5)
            elif e.key == pygame.K_4:  # Press '4' to reduce 5 defense
                PLAYER_DEFENCE.update_def(PLAYER_DEFENCE.current_def - 5)
#pylint: enable=no-member
