file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    ranges = [list(map(int, r.split("-"))) for r in f.read().split(",")]

    res = 0
    for lo, hi in ranges:
        for i in range(lo, hi + 1):
            num = str(i)
            l = len(num)
            for j in range(2, l + 1):
                if num[:l // j] * j == num:
                    res += i
                    break

    print(res)