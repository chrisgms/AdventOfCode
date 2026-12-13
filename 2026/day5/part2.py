from functools import cache
from collections import defaultdict

file = "./example1.txt"
file = "./input1.txt"

def process_instruction(instruction, digits):
    if instruction == "oct":
        return int(f"{digits:o}")
    if instruction == "bksp":
        return digits // 10
    if "->" in instruction:
        left = instruction[0]
        right = instruction[-1]
        return int(str(digits).replace(left, right))
    if "/" in instruction:
        return digits // int(instruction[1:])
    if "*" in instruction:
        return digits * int(instruction[1:])
    if digits == 0: return int(instruction)
    return digits * 10 + int(instruction)

    

with open(file) as f:
    instructions = f.readline().replace("[", "").replace("]", "").split(" ")
    results = set()
    queue = [0]

    while len(queue) > 0:
        digits = queue.pop(0)
        for instruction in instructions:
            res = process_instruction(instruction, digits)
            if res not in results and res <= 9999:
                results.add(res)
                queue.append(res)

    print(sum(results))