file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    seed, start, length = [l.strip().split(" ")[-1] for l in f.readlines()]
    start = int(start)
    length = int(length)

    password = seed
    step = 0
    while len(password) < start + length:
        substring = password[step:step+step+1]
        password = password + substring[::-1]
        step += 1

    print(password[start-1:start+length-1])