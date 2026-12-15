from maze import maze
from renderer import renderer

maze.set_size()

trigger = True
count = 1
while trigger:
    try:
        count = int(input('Count: '))
    except ValueError:
        print('ValueError, try again')
    else:
        if count > 0:
            trigger = False
        else:
            print('The value must be greater than zero, try again')

trigger = True
saved = False
while trigger:
    saved = input('Save? yes or no: ')
    if saved == 'yes':
        saved = True
        trigger = False
    elif saved == 'no':
        saved = False
        trigger = False
    else:
        print('ValueError, try again')

trigger = True
algorithm = 1
while trigger:
    try:
        algorithm = int(input('''
1. recursive backtracking
2. randomized kruskal
3. randomized prim
        
Select the algorithm: '''))
    except ValueError:
        print('ValueError, try again')
    else:
        if 3 >= algorithm > 0:
            trigger = False
        else:
            print('The value should be between 1 and 3, try again')

trigger = True
print_dead_ends_average_value = False
while trigger:
    print_dead_ends_average_value = input('Print dead ends average_value? yes or no: ')
    if print_dead_ends_average_value == 'yes':
        print_dead_ends_average_value = True
        trigger = False
    elif print_dead_ends_average_value == 'no':
        print_dead_ends_average_value = False
        trigger = False
    else:
        print('ValueError, try again')

trigger = True
print_forks_average_value = False
while trigger:
    print_forks_average_value = input('Print forks average value? yes or no: ')
    if print_forks_average_value == 'yes':
        print_forks_average_value = True
        trigger = False
    elif print_forks_average_value == 'no':
        print_forks_average_value = False
        trigger = False
    else:
        print('ValueError, try again')

dead_ends = []
forks = []
for i in range(count):
    maze.maze_generate(maze.ALGORITHMS[algorithm - 1])
    if print_dead_ends_average_value:
        dead_ends.append(maze.get_number_of_dead_ends())
    if print_forks_average_value:
        forks.append(maze.get_number_of_forks())
    renderer(saved)

if print_dead_ends_average_value:
    dead_ends_average_value = round(sum(dead_ends) / len(dead_ends), 2)
    print(f'dead ends average value: {dead_ends_average_value}')

if print_forks_average_value:
    forks_average_value = round(sum(forks) / len(forks), 2)
    print(f'forks average value: {forks_average_value}')
