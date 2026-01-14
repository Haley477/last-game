import random
import math
from LinkedList import LinkedList
from Room import Room
import pygame

# Constants For Map
PATH = "   "
WALL = "|||"
ROOM = " R "
PLAYER = " X "


class Map():
    def __init__(self, size):
        if size % 2 == 0:  # make odd for middle
            size += 1

        if (math.floor(size / 2)) % 2 == 0:
            size += 2
        print(f"size: {size}")

        self.last_tile = ""  # for when player walks over rooms
        self.player_x = 0
        self.player_y = 0
        self.last_update = 0
        self.size = size
        self.main_map = [[WALL] * size for _ in range(size)]  # Fill Map With Walls
        self.room_map = [[None] * size for _ in range(size)]  # Fill Room Map With Nones
        locations = self.make_paths(math.floor(self.size / 2), math.floor(self.size / 2))
        self.make_rooms(size // 1.2, locations)
        self.current_room = None

    def print_map(self):
        for y in range(self.size):
            for x in range(self.size):
                print(self.main_map[x][y], end="")
            print("")

    def make_paths(self, startx, starty):

        self.player_x = startx
        self.player_y = starty
        path_locations = []

        queue = LinkedList()
        queue.push(startx, starty)
        self.main_map[startx][starty] = PATH

        while (not queue.is_empty()):

            spot = queue.pop()

            path_locations.append(spot)

            x_location = spot.x
            y_location = spot.y
            directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]
            random.shuffle(directions)

            for dx, dy in directions:

                if self.valid_spot(dx + x_location, dy + y_location):
                    if self.main_map[dx + x_location][dy + y_location] != PATH:
                        queue.push(dx + x_location, dy + y_location)
                        self.main_map[dx + x_location][dy + y_location] = PATH
                        self.main_map[dx // 2 + x_location][dy // 2 + y_location] = PATH
                        if random.random() < 0.65:  # Tweak number for different shapes: lower = more turns | higher = less turns
                            break
                    elif random.random() < 0.15:  # Tweak number for different shapes: lower = more overlaps | higher = less overlaps
                        queue.push(dx + x_location, dy + y_location)
                        self.main_map[dx + x_location][dy + y_location] = PATH
                        self.main_map[dx // 2 + x_location][dy // 2 + y_location] = PATH
                        break

        return path_locations

    def valid_spot(self, x, y):
        return 0 < x < self.size - 1 and 0 < y < self.size - 1

    # Given a change in x and y, the player will be moved accordingly. Returns True if the player is walking into a room, false otherwise
    def move_player(self, dx, dy):
        if self.main_map[dx + self.player_x][dy + self.player_y] == PATH:

            self.main_map[self.player_x][self.player_y] = self.last_tile
            self.player_x += dx
            self.player_y += dy
            self.last_tile = self.main_map[self.player_x][self.player_y]
            self.main_map[self.player_x][self.player_y] = PLAYER

        elif self.main_map[dx + self.player_x][dy + self.player_y] == ROOM:
            self.main_map[self.player_x][self.player_y] = self.last_tile
            self.last_tile = ROOM
            self.player_x += dx
            self.player_y += dy
            return True

        return False

    def make_rooms(self, room_count, path_locations: list):
        random.shuffle(path_locations)
        while (room_count != 0):
            spot = path_locations.pop()
            self.main_map[spot.x][spot.y] = ROOM

            # Tell the room object if it has entrances or not
            # 0 = North, 1 = East, 2 = South, 3 = West
            dirs = [[0, -1], [1, 0], [0, 1], [-1, 0]]
            entrances = [0, 0, 0, 0]
            index = 0
            for dx, dy in dirs:
                if self.main_map[spot.x + dx][spot.y + dy] == PATH:
                    entrances[index] = 1
                index += 1

            # Make the room oject and save it to the room map
            self.room_map[spot.x][spot.y] = Room(spot.x, spot.y, random.randint(10, 20), random.randint(10, 20),
                                                 self.size, self.size, entrances=entrances)
            room_count -= 1

        self.last_tile = self.main_map[self.size // 2][self.size // 2]
        self.main_map[self.size // 2][self.size // 2] = PLAYER

    def get_room(self):
        if self.last_tile == ROOM:
            return self.room_map[self.player_x][self.player_y]
        return None  # No room at this location

    def update(self, keys):

        current_time = pygame.time.get_ticks()
        last_dir = None
        if current_time - self.last_update > 35:
            self.last_update = current_time

            if keys[pygame.K_w] and self.move_player(0, -1):
                self.current_room = self.get_room()
                last_dir = "w"
            elif keys[pygame.K_s] and self.move_player(0, 1):
                self.current_room = self.get_room()
                last_dir = "s"
            elif keys[pygame.K_a] and self.move_player(-1, 0):
                self.current_room = self.get_room()
                last_dir = "a"
            elif keys[pygame.K_d] and self.move_player(1, 0):
                self.current_room = self.get_room()
                last_dir = "d"

        if self.current_room != None:
            self.current_room.set_player(last_dir)
            return True
        return False

    # Testing the Map class


if __name__ == "__main__":
    map = Map(11)
    map.print_map()
    while (True):
        dir = input("Move: ")
        inputs = dir.split(" ")
        print(inputs)
        if inputs[0] == "w":
            map.move_player(0, -1)
        elif inputs[0] == "s":
            map.move_player(0, 1)
        elif inputs[0] == "a":
            map.move_player(-1, 0)
        elif inputs[0] == "d":
            map.move_player(1, 0)
        elif inputs[0] == "m":
            size = int(inputs[1])
            map = Map(size)
        map.print_map()

    # map.move_player(0,1)
    # map.print_map()
