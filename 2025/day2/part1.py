file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    ranges = [list(map(int, r.split("-"))) for r in f.read().split(",")]

    res = 0
    for lo, hi in ranges:
        for i in range(lo, hi + 1):
            num = str(i)
            l = len(num)
            if l % 2 == 1: continue
            a, b = num[:l//2], num[l//2:]
            if a == b: res += i

    print(res)