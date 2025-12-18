import math

file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    data = [l.strip().split() for l in f.readlines()]
    nums, ops = data[:-1], data[-1]
    nums = [list(map(int, ns)) for ns in nums]


    problems = list(zip(ops, zip(*nums)))
    res = 0
    for op, ns in problems:
        if op == "+": 
            res += sum(ns)
        else:
            res += math.prod(ns)
    
    print(res)
