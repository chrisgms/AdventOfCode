file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    banks = [list(map(int, l.strip())) for l in f.readlines()]

    res = 0
    for b in banks:
        nums = []
        l = len(b)
        start = 0
        for i in range(11, -1, -1):
            opts = b[start:l-i]
            best = max(opts)
            nums.append(best)            
            start += opts.index(best) + 1
        res += int("".join(map(str, nums)))

    print(res)