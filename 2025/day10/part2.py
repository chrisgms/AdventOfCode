file = "./example1.txt"
file = "./input1.txt"

from itertools import combinations_with_replacement
import z3

def addToIdxs(arr, idxs):
    for i in idxs:
        arr[i] += 1

with open(file) as f:
    machines = [l.strip().split(" ") for l in f.readlines()]
    for i, m in enumerate(machines):
        lights, *buttons, jolts = m

        jolts = list(map(int,jolts[1:-1].split(",")))
        len_jolts = len(jolts)

        for j, b in enumerate(buttons):
            buttons[j] = list(map(int, b[1:-1].split(",")))
        
        machines[i] = (jolts, buttons)

   
    res = 0
    for joltages, buttons in machines:
        o = z3.Optimize()
        vars = z3.Ints(f"n{i}" for i in range(len(buttons)))
        for var in vars: o.add(var >= 0)
        for i, joltage in enumerate(joltages):
            equation = 0
            for b, button in enumerate(buttons):
                if i in button:
                    equation += vars[b]
            o.add(equation == joltage)
        o.minimize(sum(vars))
        o.check()
        res += o.model().eval(sum(vars)).as_long()
    print(res)