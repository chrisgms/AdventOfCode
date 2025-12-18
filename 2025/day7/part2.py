import sys
sys.path.insert(0, '..')

from functools import cache

from utils import inBounds

file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    grid = [list(l.strip()) for l in f.readlines()]

    start = (0, grid[0].index("S"))
    
    @cache
    def run_beam(r, c):
        if r == len(grid): return 1
        if grid[r][c] == "." or grid[r][c] == "S": return run_beam(r+1, c)
        if grid[r][c] == "^":
            paths = 0
            if inBounds(grid, r+1, c-1): paths += run_beam(r+1, c-1)
            if inBounds(grid, r+1, c+1): paths += run_beam(r+1, c+1)
            return paths        

    print(run_beam(*start))

