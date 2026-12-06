import random


def recursive_backtracking(maze):
    stack = [maze.get_random_cell()]
    stack[-1].to_visit()
    while stack != []:
        if maze.get_unvisited_neighbors(stack[-1]) != []:
            neighbour = random.choice(maze.get_unvisited_neighbors(stack[-1]))
            neighbour.to_visit()
            maze.delete_wall(stack[-1], neighbour)
            stack.append(neighbour)
        else:
            del stack[-1]
