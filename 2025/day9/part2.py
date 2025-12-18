file = "./example1.txt"
file = "./input1.txt"

from itertools import combinations

def area(x1, y1, x2, y2):
    return (abs(y2 - y1) + 1) * (abs(x2-x1) + 1)


def inBounds(line, t1, t2):
    x1, y1 = t1
    x2, y2 = t2
    (lx1, ly1), (lx2, ly2) = line
    left = max(x1, x2) <= min(lx1, lx2)
    right = min(x1, x2) >= max(lx1, lx2)
    up = max(y1, y2) <= min(ly1, ly2)
    down = min(y1, y2) >= max(ly1, ly2)
    return left or right or up or down

with open(file) as f:
    tiles = [list(map(int, l.strip().split(","))) for l in f.readlines()]

    lines = list(zip(tiles, tiles[1:] + tiles[:1]))
    
    areas = [(area(*t1, *t2), t1, t2) for t1,t2 in combinations(tiles, 2)]
    areas = sorted(areas, reverse=True)
   
    for a, t1, t2 in areas:
        if all(map(lambda l: inBounds(l, t1, t2), lines)):
            print(a)
            break

