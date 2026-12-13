file = "./example1.txt"
file = "./input1.txt"

points = ["r", "o", "y", "g", "b", "v"]

with open(file) as f:
    instructions = [i for i in f.read()]
    steps = 0
    current = "r"
    for instruction in instructions:
        distance = (points.index(instruction) - points.index(current)) % 6
        if (distance == 0): distance = 6 
        current = instruction
        steps += distance
    print(steps)
    