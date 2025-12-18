file = "./example1.txt"
file = "./input1.txt"

from itertools import combinations_with_replacement

with open(file) as f:
    machines = [l.strip().split(" ") for l in f.readlines()]
    for i, m in enumerate(machines):
        lights, *buttons, jolts = m

        lights = lights[1:-1].replace(".", "0").replace("#", "1")
        len_lights = len(lights)
        lights = int(lights, 2)

        for j, b in enumerate(buttons):
            bits = ["0"] * len_lights
            b = map(int, b[1:-1].split(","))
            for n in b:
                bits[n] = "1"
            buttons[j] = int("".join(bits), 2)
        
        machines[i] = (lights, buttons)

    res = 0
    for l, b in machines:
        combinations = 0
        while True:
            combinations += 1
            combos = combinations_with_replacement(b, combinations)
            for combo in combos:
                lights = 0
                for button in combo:
                    lights ^= button
                if lights == l:
                    res += combinations
                    break
            else:
                continue
            break
    print(res)