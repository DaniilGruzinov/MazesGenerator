from algorithms.backtracking import recursive_backtracking
from algorithms.prim import randomized_prim
from  algorithms.kruskal import randomized_kruskal
from cell import Cell

import  pygame

import random


class Maze:
    DIRECTIONS = [
        (0, -1),
        (1, 0),
        (0, 1),
        (-1, 0)
    ]

    ALGORITHMS = ['recursive_backtracking', 'prim', 'kruskal']

    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.grid = [
            [Cell(x, y) for x in range(width)]
            for y in range(height)
        ]

    def get_unvisited_neighbors(self, cell):
        neighbors = []

        x, y = cell.x, cell.y

        for dx, dy in self.DIRECTIONS:
            nx = x + dx
            ny = y + dy

            # проверяем границы лабиринта
            if 0 <= nx < self.width and 0 <= ny < self.height:

                neighbor = self.grid[ny][nx]

                if not neighbor.visited:
                    neighbors.append(neighbor)

        return neighbors

    def get_neighbors(self, cell):
        neighbors = []

        x, y = cell.x, cell.y

        for dx, dy in self.DIRECTIONS:
            nx = x + dx
            ny = y + dy

            # проверяем границы лабиринта
            if 0 <= nx < self.width and 0 <= ny < self.height:

                neighbor = self.grid[ny][nx]

                neighbors.append(neighbor)

        return neighbors

    def get_visited_neighbors(self, cell):
        neighbors = []

        x, y = cell.x, cell.y

        for dx, dy in self.DIRECTIONS:
            nx = x + dx
            ny = y + dy

            # проверяем границы лабиринта
            if 0 <= nx < self.width and 0 <= ny < self.height:

                neighbor = self.grid[ny][nx]

                if neighbor.visited:
                    neighbors.append(neighbor)

        return neighbors

    def get_random_cell(self):
        random_row = random.choice(self.grid)
        return random.choice(random_row)

    def delete_wall(self, cell_1, cell_2):
        x_1 = cell_1.x
        y_1 = cell_1.y

        x_2 = cell_2.x
        y_2 = cell_2.y

        for index, (dx, dy) in enumerate(self.DIRECTIONS):
            nx = x_2 - x_1
            ny = y_2 - y_1

            if nx == dx and ny == dy:
                cell_1.delete_wall(index)

        for index, (dx, dy) in enumerate(self.DIRECTIONS):
            nx = x_1 - x_2
            ny = y_1 - y_2

            if nx == dx and ny == dy:
                cell_2.delete_wall(index)

    def make_entrance(self):
        lower_left_corner = self.grid[len(self.grid) - 1][0]
        lower_left_corner.delete_wall(3)

    def make_exit(self):
        upper_right_corner = self.grid[0][len(self.grid[0]) - 1]
        upper_right_corner.delete_wall(1)

    def get_all_edges(self):
        edges = []

        for y in range(self.height):
            for x in range(self.width):
                cell = self.grid[y][x]

                # Правая клетка
                if x + 1 < self.width:
                    neighbor = self.grid[y][x + 1]
                    edges.append((cell, neighbor))

                # Нижняя клетка
                if y + 1 < self.height:
                    neighbor = self.grid[y + 1][x]
                    edges.append((cell, neighbor))

        return edges

    def set_width(self):
        trigger = True
        while trigger:
            try:
                self.width = int(input('width: '))
            except ValueError:
                print('ValueError, try again')
            else:
                if self.width > 0:
                    trigger = False
                else:
                    print('The value must be greater than zero, try again')

    def sit_height(self):
        trigger = True
        while trigger:
            try:
                self.height = int(input('height: '))
            except ValueError:
                print('ValueError, try again')
            else:
                if self.height > 0:
                    trigger = False
                else:
                    print('The value must be greater than zero, try again')

    def create_grid(self):
        self.grid = [
            [Cell(x, y) for x in range(self.width)]
            for y in range(self.height)
        ]

    def set_size(self):
        self.set_width()
        self.sit_height()
        self.create_grid()

    @staticmethod
    def maze_generate(algorithm):
        if algorithm == 'recursive_backtracking':
            maze.reset()
            recursive_backtracking(maze)
            maze.make_entrance()
            maze.make_exit()
        elif algorithm == 'prim':
            maze.reset()
            randomized_prim(maze)
            maze.make_entrance()
            maze.make_exit()
        elif algorithm == 'kruskal':
            maze.reset()
            randomized_kruskal(maze)
            maze.make_entrance()
            maze.make_exit()

    def draw(self):
        screen.fill((255, 255, 255))
        for row_index, row in enumerate(self.grid):
            for element_index, element in enumerate(row):
                for wall_index, wall in enumerate(element.walls):
                    if wall:
                        if wall_index == 0:
                            pygame.draw.rect(screen, (0, 0, 0), (element_index * cell_size + 15, row_index * cell_size + 15, cell_size, 2))
                        elif wall_index == 1:
                            pygame.draw.rect(screen, (0, 0, 0), (element_index * cell_size + 18 + 15, row_index * cell_size + 15, 2, cell_size))
                        elif wall_index == 2:
                            pygame.draw.rect(screen, (0, 0, 0), (element_index * cell_size + 15, row_index * cell_size + 18 + 15, cell_size, 2))
                        elif wall_index == 3:
                            pygame.draw.rect(screen, (0, 0, 0), (element_index * cell_size + 15, row_index * cell_size + 15, 2, cell_size))

        pygame.draw.rect(screen, (0, 0, 0), (13, 13, 4, len(self.grid) * cell_size - cell_size + 4))
        pygame.draw.rect(screen, (0, 0, 0), (13, 13, len(self.grid[0]) * cell_size + 4, 4))
        pygame.draw.rect(screen, (0, 0, 0), (len(self.grid[0]) * cell_size + 15, 13 + 20, 2, len(self.grid) * cell_size + 4 - cell_size))
        pygame.draw.rect(screen, (0, 0, 0), (13, len(self.grid) * cell_size + 15 - 2, len(self.grid[0]) * cell_size + 4, 4))

    def reset(self):
        for row in self.grid:
            for cell in row:
                cell.reset()

    def get_number_of_dead_ends(self):
        dead_ends = 0
        for row in self.grid:
            for cell in row:
                walls_count = 0
                for wall in cell.walls:
                    if wall:
                        walls_count += 1
                if walls_count == 3:
                    dead_ends += 1
        return dead_ends

    def get_number_of_forks(self):
        forks = 0
        for row in self.grid:
            for cell in row:
                walls_count = 0
                for wall in cell.walls:
                    if wall:
                        walls_count += 1
                if walls_count < 2:
                    forks += 1
        return forks


maze = Maze(60, 60)

cell_size = 20
screen = pygame.display.set_mode((maze.width * cell_size + 30, maze.height * cell_size + 30))
