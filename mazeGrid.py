import time

class mazeCell:

    def __init__(self):
        self.type = 0

    def __str__(self):
        return str(self.type)

class mazeGrid:

    def __init__(self, length=15):
        grid = []
        for i in range(length):
            row = []
            for j in range(length):
                row.append(mazeCell())
            grid.append(row)
        self.grid = grid

    def GenerateOuterWalls(self):
        for i in range(len(self.grid)):
            self.grid[0][i].type = 1
            self.grid[i][0].type = 1
            self.grid[len(self.grid)-1][i].type = 1
            self.grid[i][len(self.grid)-1].type = 1

    def GridPrint(self):
        for i in range(len(self.grid)):
            for j in range(len(self.grid[i])):
                print(f"{self.grid[i][j]} ", end="")
            print()