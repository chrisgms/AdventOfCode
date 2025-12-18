file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    rotations = [(l.strip()[:1], int(l.strip()[1:]), ) for l in f.readlines()]

    dial = 50
    res = 0
    for dir, amt in rotations:
        scaler = 1 if dir == "R" else -1
        turn = scaler * amt

        next = dial + turn
        revs = abs(next) // 100
        res += revs
        if (dial != 0 and next <= 0): res += 1

        dial = (next) % 100



    print(res)
        