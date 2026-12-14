import mazeGrid

if __name__ == "__main__":
    maze = mazeGrid.mazeGrid(7)
    maze.GridPrint()
    print()
    maze.GenerateOuterWalls()
    maze.GridPrint()