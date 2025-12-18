import math

file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    data = [l.strip("\n") for l in f.readlines()]
    data = list(zip(*data))

    problems = []
    problem = []
    for r in data:
        if set(r) == {" "}:
            problems.append(problem)
            problem = []
        else:
            if len(problem) == 0:
                problem.append(r[-1]) #op
                problem.append(int("".join(r[:-1])))
            else:
                problem.append(int("".join(r)))
    problems.append(problem)

    res = 0
    for op, *ns in problems:
        if op == "+": 
            res += sum(ns)
        else:
            res += math.prod(ns)
    
    print(res)
