import sys
sys.path.insert(0, '..')

from collections import deque

from utils import inBounds

file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    grid = [list(l.strip()) for l in f.readlines()]

    start = (0, grid[0].index("S"))
    splits = 0

    q = deque([start])
    seen = set([start])
    while len(q):
        r, c = q.popleft()
        nr = r + 1

        if nr >= len(grid): continue

        if grid[nr][c] == "." and (nr, c) not in seen:
            seen.add((nr, c))
            q.append((nr, c))
        elif grid[nr][c] == "^":
            left = (nr, c-1)
            right = (nr, c+1)
            did_split = False
            if inBounds(grid, *left) and grid[left[0]][left[1]] == "." and left not in seen:
                seen.add(left)
                q.append(left)
                did_split = True
            if inBounds(grid, *right) and grid[right[0]][right[1]] == "." and right not in seen:
                seen.add(right)
                q.append(right)
                did_split = True
            if did_split: splits += 1
        

    print(splits)

