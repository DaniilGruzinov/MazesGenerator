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

for i in range(count):
    maze.maze_generate('recursive_backtracking')
    renderer(saved)
