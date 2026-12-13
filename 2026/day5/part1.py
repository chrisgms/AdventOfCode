from itertools import product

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
    perms = list(product(instructions, repeat=3))
    results = set()
    for perm in perms:
        digits = 0
        for instruction in perm:
            digits = process_instruction(instruction, digits)
        results.add(digits)
    print(sum(results))