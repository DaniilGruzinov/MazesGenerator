class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        # Стены: верх, право, низ, лево
        self.walls = [True, True, True, True]

        self.visited = False

    def delete_wall(self, wall):
        self.walls[wall] = False

    def to_visit(self):
        self.visited = True

    def reset(self):
        self.walls = [True, True, True, True]
        self.visited = False
