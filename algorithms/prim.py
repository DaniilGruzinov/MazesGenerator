import random

def randomized_prim(maze):
    start = maze.get_random_cell()

    start.visited = True

    frontier = maze.get_unvisited_neighbors(start)

    while frontier != []:
        current = random.choice(frontier)
        frontier.remove(current)

        neighbors = maze.get_visited_neighbors(current)
        neighbor = random.choice(neighbors)

        maze.delete_wall(current, neighbor)

        current.to_visit()

        for neighbor in maze.get_unvisited_neighbors(current):
            if neighbor not in frontier:
                frontier.append(neighbor)

