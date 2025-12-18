file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    fresh, available = [l.splitlines() for l in f.read().split("\n\n")]
    fresh = [list(map(int, r.split("-"))) for r in fresh]
    available = list(map(int, available))
    
    res = 0
    for ing in available:
        for lo, hi in fresh:
            if lo <= ing <= hi:
                res += 1
                break

    print(res)