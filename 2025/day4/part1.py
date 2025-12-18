import sys
sys.path.insert(0, '..')

from utils import DIRECTIONS, inBounds

file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    rows = [l.strip() for l in f.readlines()]
    
    res = 0
    for r, row in enumerate(rows):
        for c, col in enumerate(row):
            if rows[r][c] != "@": continue
            neighbours = 0
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0: continue
                    nr, nc = r + dr, c + dc
                    if not inBounds(rows, nr, nc): continue
                    if rows[nr][nc] == "@": neighbours += 1
            
            if neighbours < 4:
                res += 1

    print(res)
                    
