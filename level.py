import random

import pygame

LEVELE = [
    "################################",
    "#..............................#",
    "#..........####................#",
    "#..........#..........#........#",
    "#..........#..........#........#",
    "#..............................#",
    "#....##..........#.............#",
    "#....##..........#.............#",
    "#..............................#",
    "#..P...........................#",
    "#..............................#",
    "#..................######......#",
    "#..............................#",
    "#......###.....................#",
    "#......###.........#...........#",
    "#..................#...........#",
    "#..............................#",
    "################################",
]


class Level:

    def __init__(self, tile_size, wall_color):

        self.tile_size = tile_size
        self.wall_color = wall_color
        self.walls = []
        self.free_cells = []
        self.player_start = (tile_size * 2, tile_size * 2)

        self._buildMap()

    def _buildMap(self):
        ts = self.tile_size
        for row, line in enumerate(LEVELE):
            for col, char in enumerate(line):
                x = col * ts
                y = row * ts
                center = (x + ts // 2, y + ts // 2)

                if char == "#":
                    self.walls.append(pygame.Rect(x, y, ts, ts))
                else:
                    self.free_cells.append(center)
                    if char == "P":
                        self.player_start = center

    def random_free_cell(self, avoid_pos=None, min_dist=0, max_dist=None):
        if avoid_pos is None:
            return random.choice(self.free_cells)

        point = pygame.Vector2(avoid_pos)

        coolCells = []
        for cell in self.free_cells:
            dist = point.distance_to(cell)
            if dist < min_dist:
                continue
            if max_dist is not None and dist > max_dist:
                continue
            coolCells.append(cell)

        return random.choice(coolCells) if coolCells else None


    def draw(self, surface):
        for wall in self.walls:
            pygame.draw.rect(surface, self.wall_color, wall)