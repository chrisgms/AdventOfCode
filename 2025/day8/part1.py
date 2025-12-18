# file = "./example1.txt"
# iters = 10
file = "./input1.txt"
iters = 1000


import math

with open(file) as f:
    boxes = [list(map(int, l.strip().split(","))) for l in f.readlines()]

    pairs = []
    for i in range(len(boxes)):
        x1, y1, z1 = boxes[i]
        for j in range(i + 1, len(boxes)):
            x2, y2, z2 = boxes[j]

            d = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)

            pairs.append((d, i, j))

    pairs = sorted(pairs)
    
    circuits = []
    seen = {}
    for k in range(iters):
        _, i, j = pairs[k]
        if i in seen and j in seen:
            if seen[i] == seen[j]: continue
            old_idx = seen[j]
            circuits[seen[i]] |= circuits[old_idx]
            for b in circuits[old_idx]: 
                seen[b] = seen[i]
            circuits[old_idx] = set()
        elif i not in seen and j not in seen:
            circuits.append(set([i, j]))
            seen[i] = len(circuits) - 1 
            seen[j] = len(circuits) - 1 
        elif i in seen:
            circuits[seen[i]].add(j)
            seen[j] = seen[i]
        elif j in seen:
            circuits[seen[j]].add(i)
            seen[i] = seen[j]


    circuits = sorted(circuits, key=lambda x: len(x), reverse=True)
    print(math.prod(map(len, circuits[:3])))
    