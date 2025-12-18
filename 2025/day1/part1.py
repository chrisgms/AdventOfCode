file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    rotations = [(l.strip()[:1], int(l.strip()[1:]), ) for l in f.readlines()]

    dial = 50
    res = 0
    for dir, amt in rotations:
        scaler = 1 if dir == "R" else -1
        dial = (dial + scaler * amt) % 100
        if dial == 0:
            res += 1

    print(res)
        