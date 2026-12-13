file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    trees = []
    for y, line in enumerate(f.readlines()):
        for x, cell in enumerate(line.strip()):
            if cell == "#":
                trees.append((x, y))

    tree_set = set(trees)

    squares = 0
    for idx in range(len(trees)):
        x, y = trees[idx]
        for idx2 in range(idx + 1, len(trees)):
            x2, y2 = trees[idx2]
            dx = x2 - x
            dy = y2 - y
            if (x - dy, y + dx) in tree_set and (x2 - dy, y2 + dx) in tree_set:
                squares += 1
                
    print(squares//2)

