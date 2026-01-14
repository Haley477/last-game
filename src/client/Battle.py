# battle.py
import time

import pygame
import sys
from COLOR import Color

pygame.init()

# Game Window Constants
width = 1000
height = 563
FPS = 30

# Setup Display
screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
pygame.display.set_caption("Last Game")



# Setup Clock Speed
clock = pygame.time.Clock()
delta_time = 0
last_change_time = time.time()
#Used to indicate when the character and enemy should switch to the second one
change_interval = 1
#To help to know if the fight scene is active or not
inBattle = False

def main():
    global last_change_time, inBattle
    running = True
    while running:
        # Handle PyGame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    #Changes battle to be true or false when f is pushed
                if event.key == pygame.K_f:
                    inBattle = not inBattle

        #Initializing the fighting box
        fightBoxRect = (width/4+20, 35, width/2.11, height/2-20)

        #What allows the fight scene to be toggled onto the screen
        if not inBattle:
            screen.fill(Color.get_color('WHITE')())
            pygame.draw.rect(screen, Color.get_color('GRAY')(), fightBoxRect)
        if inBattle:
            screen.fill(Color.get_color('GRAY')(),(width/4+20, 35, width/2.11, height/2-20))  # Clear just the battle area
            setup_battle(screen, width, height, inBattle)

        # Update PyGame screen
        pygame.display.flip()

        # Tick clock
        delta_time = clock.tick(
            FPS)  # Use delta time when calculating character movement, so the character moves independently of the fps

    # Quit the Pygame window when Pygame's quit event is called
    pygame.quit()
    sys.exit()

#Sets up character and enemy
character1 = pygame.image.load('BattleScene/Images/Character/main_1.png')
character2 = pygame.image.load('BattleScene/Images/Character/main_2.png')
enemy1 = pygame.image.load('BattleScene/Images/Enemy/Enemy_1.png')
enemy2 = pygame.image.load('BattleScene/Images/Enemy/Enemy_2.png')

#Scale images to appropriate sizes
character1 = pygame.transform.scale(character1, (200, 200))
character2 = pygame.transform.scale(character2, (200, 200))
enemy1 = pygame.transform.scale(enemy1, (200, 200))
enemy2 = pygame.transform.scale(enemy2, (200, 200))

#Set images positions
char1Image = character1.get_rect(center=(width / 3 + 50, height / 3))
char2Image = character2.get_rect(center=(width / 3 + 50, height / 3))
enemy1Image = enemy1.get_rect(center=(width / 2 + 150, height / 3))
enemy2Image = enemy2.get_rect(center=(width / 2 + 150, height / 3 - 20))


currImage = character1
currImage2 = enemy1
def setup_battle(screen, width, height, inBattle):
    global last_change_time, currImage, currImage2, character1, character2, enemy1, enemy2, char1Image, enemy1Image

    # Set up the battle-related positions and elements
    fontTTPR = pygame.font.Font('BattleScene/Fonts/ToThePointRegular.ttf', 70)
    textBattle = fontTTPR.render("Battle", True, Color.get_color('WHITE')())
    BattleRect = textBattle.get_rect(center=(width / 2, height / 10))

    # Drawing the battle components
    if inBattle:
        current_time = time.time()
        if current_time - last_change_time >= change_interval:
            if currImage == character1 and currImage2 == enemy1: #Switches the characters to the first one
                currImage = character2
                currImage2 = enemy2
            else:
                currImage = character1
                currImage2 = enemy1

            last_change_time = current_time

        screen.blit(currImage, char1Image)
        screen.blit(currImage2, enemy1Image)
        screen.blit(textBattle, BattleRect)


if __name__ == "__main__":
    main()

