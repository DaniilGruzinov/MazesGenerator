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
1. recursive_backtracking
2. randomized_kruskal
3. randomized_prim
        
Select the algorithm:
'''))
    except ValueError:
        print('ValueError, try again')
    else:
        if 3 >= algorithm > 0:
            trigger = False
        else:
            print('The value should be between 1 and 3, try again')

for i in range(count):
    maze.maze_generate(maze.ALGORITHMS[algorithm - 1])
    renderer(saved)
