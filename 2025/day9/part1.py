file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    tiles = [list(map(int, l.strip().split(","))) for l in f.readlines()]

    best_area = float("-inf")
    for i, (y1, x1) in enumerate(tiles):
        for j, (y2, x2) in enumerate(tiles[i:], start=i+1):
            area = (abs(y2 - y1) + 1) * (abs(x2-x1) + 1)
            best_area = max(best_area, area)

    print(best_area)  