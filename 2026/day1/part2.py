file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    ids = [int(line.strip()) for line in f.readlines()]
    counts = {}
    for id in ids:
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1
    sorted_keys = sorted(counts, key=counts.get, reverse=True)
    print(sorted_keys[-1] * sorted_keys[-2] * sorted_keys[-3])