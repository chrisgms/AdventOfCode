file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    instructions = []
    for l in f.readlines():
        data = l.strip().split(" ")
        subtraction = "-" in data
        conditional = "if" in data
        lesser = "<" in data

        instruction = {"cond": conditional, "less": lesser}
        if subtraction: 
            instruction["op"] = "-"
            instruction["amt"] = int(data[2])
        else: 
            instruction["op"] = "+"
            instruction["amt"] = int(data[4])

        if conditional:
            instruction["cond_amt"] = int(data[-1])
        
        instructions.append(instruction)

    acc = 2026
    for instruction in instructions:
        if instruction["cond"]:
            if instruction["less"] and acc >= instruction["cond_amt"]: continue
            elif not instruction["less"] and acc <= instruction["cond_amt"]: continue
        
        if instruction["op"] == "-": acc = instruction["amt"] - acc
        else: acc += instruction["amt"]

    print(acc)

        

