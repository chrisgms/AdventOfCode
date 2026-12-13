file = "./example1.txt"
file = "./input1.txt"

INF = 2 << 64

with open(file) as f:
    instrs = f.read().rstrip().split("\n")

def cond_ranges(cond: str):
    # Returns the range that match the condition, 
    #  and the range that does not match the condition
    match cond.split():
        case ["acc", "<", a]:
            return (-INF, int(a) - 1), (int(a), INF)
        case ["acc", ">", a]:
            return (int(a) + 1, INF), (-INF, int(a))
        case _:
            raise ValueError("Empty condition")

def intersect(ranges, cond_range):
    lo, hi = cond_range
    return [(max(mn, lo), min(mx, hi)) for (mn, mx) in ranges if mn <= hi and mx >= lo]

def merge(ranges):
    # combines any overlapping ranges
    # [(1, 4), (2, 3), (3, 5), (8, 10)] => [(1, 5), (8, 10)]
    # Expects inputs to be partially ordered: ranges[i][0] <= ranges[j][0] if i < j
    if not ranges:
        return []
    last_range = ranges[0]
    out = [last_range]
    for mn, mx in ranges:
        if mn <= last_range[1] + 1:
            last_range = (last_range[0], max(last_range[1], mx))
            out[-1] = last_range
        else:
            last_range = (mn, mx)
            out.append(last_range)
    return out

def msort(range_lst1, range_lst2):
    i = j = 0
    imax, jmax = len(range_lst1), len(range_lst2)
    merged = []
    while i < imax and j < jmax:
        if range_lst1[i] <= range_lst2[j]:
            merged.append(range_lst1[i])
            i += 1
        else:
            merged.append(range_lst2[j])
            j += 1
    merged.extend([*range_lst1[i:], *range_lst2[j:]])
    return merged

def rev(outp_ranges, expr: str, cond: str):
    match expr.split():
        case ["acc", "=", "acc", "+", x]:
            inp_ranges = [(mn - int(x), mx - int(x)) for mn, mx in outp_ranges]
        case ["acc", "=", x, "-", "acc"]:
            inp_ranges = [(int(x) - mx, int(x) - mn) for mn, mx in outp_ranges[::-1]]
        case _:
            raise ValueError(f"Could not parse {expr=}")
    if cond:
        pos, neg = cond_ranges(cond)
        inp_ranges = merge(msort(intersect(inp_ranges, pos), intersect(outp_ranges, neg)))
    return inp_ranges

inp_ranges = [(2026, 2026)]
for instr in reversed(instrs):
    expr, cond = instr, ""
    if "if" in instr:
        expr, cond = instr.split("if", maxsplit=1)
    inp_ranges = rev(inp_ranges, expr, cond)

ans = sum((r[1] - r[0] + 1) for r in inp_ranges)
print(ans)