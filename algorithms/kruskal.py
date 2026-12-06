import random
from DSU import DSU

def randomized_kruskal(maze):
    edges = maze.get_all_edges()

    random.shuffle(edges)

    dsu = DSU(maze.width * maze.height)

    connections = 0

    for cell_1, cell_2 in edges:

        id_1 = cell_1.y * maze.width + cell_1.x
        id_2 = cell_2.y * maze.width + cell_2.x

        if dsu.union(id_1, id_2):

            maze.delete_wall(cell_1, cell_2)

            connections += 1

            if connections == maze.width * maze.height - 1:
                break