import pygame
from maze import maze
from exporter import save_maze

pygame.init()

cell_size = 20
width = maze.width * cell_size
height = maze.height * cell_size
fps = 10

# screen = pygame.display.set_mode((maze.width * cell_size + 30, maze.height * cell_size + 30))
pygame.display.set_caption("Maze")

clock = pygame.time.Clock()


def renderer(saved = False):
    running = True
    screen = pygame.display.set_mode((maze.width * cell_size + 30, maze.height * cell_size + 30))

    if saved:
        maze.draw()
        pygame.display.flip()
        save_maze(screen)
        clock.tick(fps)
    else:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            maze.draw()

            pygame.display.flip()

            clock.tick(fps)
