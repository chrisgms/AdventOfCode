file = "./example1.txt"
file = "./input1.txt"

points = ["r", "o", "y", "g", "b", "v"]

def get_distance(current, instruction):
    distance = (points.index(instruction) - points.index(current)) % 6
    if (distance == 0): distance = 6 
    return distance

with open(file) as f:
    instructions = [i for i in f.read()]
    steps = 0
    current = "r"

    available_instructions = {}
    for instruction in instructions:
        if instruction not in available_instructions:
            available_instructions[instruction] = 1
        else:
            available_instructions[instruction] += 1

    total_instructions = len(instructions)

    while total_instructions > 0:
        total_instructions -= 1
        distance = 0
        for instruction in available_instructions:
            if available_instructions[instruction] > 0:
                potential_distance = get_distance(current, instruction)
                if potential_distance > distance:
                    distance = potential_distance
                    next_instruction = instruction
        available_instructions[next_instruction] -= 1
        steps += distance
        current = next_instruction

    print(steps)
    