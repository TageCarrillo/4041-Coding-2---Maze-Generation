import time
import random

class mazeCell:

    def __init__(self):
        self.type = 1
        #0 = free
        #1 = wall
        #2 = visited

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
        self.length = length

    def GridPrint(self):
        reset = "\033[0m"
        for i in range(len(self.grid)):
            for j in range(len(self.grid[i])):
                match self.grid[i][j].type:
                    case 1:
                        color = "\033[36m■"
                    case 2:
                        color = " "
                print(f"{color}{reset} ", end="")
            print()
        print()

    def mazeGen(self):
        self.grid[0][int(len(self.grid)/2)].type = 2
        self.grid[len(self.grid)-1][int(len(self.grid)/2)].type = 2
        self.grid[1][int(len(self.grid)/2)].type = 2
        trackback = [(1, int(len(self.grid)/2))]
        choices = [1, 2, 3 ,4]
        #1 = up
        #2 = down
        #3 = left
        #4 = right
        self.GridPrint()
        while (len(trackback) > 0):
            choices = [1, 2, 3 ,4]
            random.shuffle(choices)
            while (len(choices) != 0 and choices[0] != 5):
                x = trackback[0][0]
                y = trackback[0][1]
                match choices[0]:
                    case 1:
                        if (y-2 > 0 and self.grid[x][y-2].type == 1):
                            trackback.insert(0, (x, y-2))
                            self.grid[x][y-2].type = 2
                            self.grid[x][y-1].type = 2
                            choices = [5]
                        else:
                            choices.pop(0)
                    case 2:
                        if (y+2 < self.length and self.grid[x][y+2].type == 1):
                            trackback.insert(0, (x, y+2))
                            self.grid[x][y+2].type = 2
                            self.grid[x][y+1].type = 2
                            choices = [5]
                        else:
                            choices.pop(0)
                    case 3:
                        if (x-2 > 0 and self.grid[x-2][y].type == 1):
                            trackback.insert(0, (x-2, y))
                            self.grid[x-2][y].type = 2
                            self.grid[x-1][y].type = 2
                            choices = [5]
                        else:
                            choices.pop(0)
                    case 4:
                        if (x+2 < self.length and self.grid[x+2][y].type == 1):
                            trackback.insert(0, (x+2, y))
                            self.grid[x+2][y].type = 2
                            self.grid[x+1][y].type = 2
                            choices = [5]
                        else:
                            choices.pop(0)
            if (len(choices) == 0):
                trackback.pop(0)
                random.shuffle(trackback)

            time.sleep(0.005)
            self.GridPrint()
        return