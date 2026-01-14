import pygame

FLOOR = "   "
WALL = "|||"
DOOR = "{;}"
PLAYER = " X "


class Room():
    def __init__(self, x_pos, y_pos, x_size, y_size, width, height, entrances):

        self.x_size = x_size if x_size % 2 != 0 else x_size + 1
        self.y_size = y_size if y_size % 2 != 0 else y_size + 1
        self.items = []
        self.npcs = []
        self.objects = []
        self.entrances = entrances  # 4 len Array of 0 or 1 where 1 means door and 0 means no door: [1,1,1,1] = [north, east, south, west]
        self.room_map = [[FLOOR] * self.y_size for _ in range(self.x_size)]  # Fill Map With FLOORs

        self.last_update = 0
        self.player_x = 0
        self.player_y = 0
        self.make_room()

    def make_room(self):
        # border room with walls
        for y in range(self.y_size):
            for x in range(self.x_size):
                if x == 0 or x == self.x_size - 1 or y == 0 or y == self.y_size - 1:
                    self.room_map[x][y] = WALL

        # Add entrances to room
        if self.entrances[0] == 1:
            self.room_map[(self.x_size // 2)][0] = DOOR
        if self.entrances[1] == 1:
            self.room_map[self.x_size - 1][(self.y_size // 2)] = DOOR
        if self.entrances[2] == 1:
            self.room_map[(self.x_size // 2)][self.y_size - 1] = DOOR
        if self.entrances[3] == 1:
            self.room_map[0][(self.y_size // 2)] = DOOR

    # For testing purposes
    def print_room(self):
        for y in range(self.y_size):
            for x in range(self.x_size):
                print(self.room_map[x][y], end="")
            print("")

    # When the player enters a room place them in the right spot
    def set_player(self, last_dir):

        if last_dir == "w":
            self.room_map[(self.x_size // 2)][self.y_size - 2] = PLAYER
            self.player_x = (self.x_size // 2)
            self.player_y = self.y_size - 2

        elif last_dir == "s":
            self.room_map[(self.x_size // 2)][1] = PLAYER
            self.player_x = (self.x_size // 2)
            self.player_y = 1

        elif last_dir == "d":
            self.room_map[1][(self.y_size // 2)] = PLAYER
            self.player_x = 1
            self.player_y = (self.y_size // 2)

        elif last_dir == "a":
            self.room_map[self.x_size - 2][(self.y_size // 2)] = PLAYER
            self.player_x = self.x_size - 2
            self.player_y = (self.y_size // 2)

    # Move the player around the room and check for doors
    # Return True if the player has left the room
    def update(self, keys, map):

        current_time = pygame.time.get_ticks()
        leave_room = False

        if current_time - self.last_update > 35:
            self.last_update = current_time

            if keys[pygame.K_w] and self.move_player(0, -1):
                map.move_player(0, -1)
                leave_room = True

            elif keys[pygame.K_s] and self.move_player(0, 1):
                map.move_player(0, 1)
                leave_room = True

            elif keys[pygame.K_a] and self.move_player(-1, 0):
                map.move_player(-1, 0)
                leave_room = True

            elif keys[pygame.K_d] and self.move_player(1, 0):
                map.move_player(1, 0)
                leave_room = True

        if leave_room:
            map.current_room = None
            self.room_map[self.player_x][self.player_y] = FLOOR
        return leave_room

    # Move player and see if they are moving into a wall or door
    # Return True if they are moving into a door
    # Return False if they are moving into a wall
    def move_player(self, x, y):
        if self.room_map[self.player_x + x][self.player_y + y] == FLOOR:
            self.room_map[self.player_x][self.player_y] = FLOOR
            self.player_x += x
            self.player_y += y
            self.room_map[self.player_x][self.player_y] = PLAYER

        elif self.room_map[self.player_x + x][self.player_y + y] == DOOR:
            return True
        return False


if __name__ == "__main__":
    room = Room(0, 0, 13, 23, 100, 100, [1, 1, 1, 1])
    room.print_room()

