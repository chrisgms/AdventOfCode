file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    fresh, _ = [l.splitlines() for l in f.read().split("\n\n")]
    fresh = sorted([list(map(int, r.split("-"))) for r in fresh])
    
    curr_idx = 0
    while True and curr_idx < len(fresh) - 1:
        curr_lo, curr_hi = fresh[curr_idx]
        next_lo, next_hi = fresh[curr_idx + 1] 

        if curr_hi >= next_lo:
            fresh = fresh[:curr_idx] + [[curr_lo, max(curr_hi, next_hi)]] + fresh[curr_idx + 2:]
        else:
            curr_idx += 1

    res = 0
    for lo, hi in fresh:
        res += hi - lo + 1
    
    print(res)
