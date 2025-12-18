file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    banks = [l.strip() for l in f.readlines()]

    res = 0
    for b in banks:
        best = float("-inf")
        for i in range(len(b)):
            for j in range(i+1, len(b)):
                best = max(best, int(b[i] + b[j]))
        res += best

    print(res)