import pygame

class Inventory:
    def __init__(self, x=50, y=300, box_size=50, border=5, cols=4, rows=4):
        self.x = x
        self.y = y
        self.box_size = box_size
        self.border = border
        self.col = cols
        self.rows = rows
        self.items = [[None for _ in range(rows)] for _ in range(cols)]  # Grid to store items

    # Draw everything, including hover effects
    def draw(self, screen):
        # Get hovered slot
        hover_x, hover_y = self.Get_pos()

        # Draw background
        pygame.draw.rect(screen, (0, 0, 0),
                         (self.x, self.y, (self.box_size + self.border) * self.col + self.border,
                          (self.box_size + self.border) * self.rows + self.border))

        # Draw slots
        for x in range(self.col):
            for y in range(self.rows):
                rect = (self.x + (self.box_size + self.border) * x + self.border,
                        self.y + (self.box_size + self.border) * y + self.border,
                        self.box_size, self.box_size)

                # Determine color (highlight if hovered)
                if (x, y) == (hover_x, hover_y) and self.In_grid(x, y):
                    color = (200, 200, 200)  # Light gray highlight
                else:
                    color = (250, 250, 250)  # Default slot color

                pygame.draw.rect(screen, color, rect)

                # Draw item if present
                if self.items[x][y]:
                    screen.blit(self.items[x][y][0].resize(self.box_size), rect)
                    font = pygame.font.Font(pygame.font.match_font("calibri"), 26)
                    obj = font.render(str(self.items[x][y][1]), True, (0, 0, 0))
                    screen.blit(obj, (rect[0] + self.box_size // 2, rect[1] + self.box_size // 2))

                # Draw a dark outline if hovering over this slot
                if (x, y) == (hover_x, hover_y) and self.In_grid(x, y):
                    pygame.draw.rect(screen, (100, 100, 100), rect, 3)  # Dark gray border

    # Get the square that the mouse is over
    def Get_pos(self):
        mouse = pygame.mouse.get_pos()
        x = (mouse[0] - self.x) // (self.box_size + self.border)
        y = (mouse[1] - self.y) // (self.box_size + self.border)
        return (x, y)

    # Add an item/s
    def Add(self, Item, xy):
        x, y = xy
        if self.items[x][y]:
            if self.items[x][y][0].id == Item[0].id:
                self.items[x][y][1] += Item[1]
            else:
                temp = self.items[x][y]
                self.items[x][y] = Item
                return temp
        else:
            self.items[x][y] = Item

    # Check whether the mouse is in the grid
    def In_grid(self, x, y):
        return 0 <= x < self.col and 0 <= y < self.rows