import math
file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    seed, start, length = [l.strip().split(" ")[-1] for l in f.readlines()]
    start = int(start)
    length = int(length)
    start += 100_000_000_000_000
    sl = len(seed)

    chars = {}
    for i in range(len(seed)):
        chars[i] = seed[i]
        
    def char_at_idx(idx):
        if idx in chars:
            return chars[idx]

        n = int((1 + math.sqrt(8 * (idx - sl) + 1)) // 2)
        k = int(idx - sl - n * (n - 1) / 2)
        j = 2 * n - 2 - k
        chars[j] = char_at_idx(j)
        return chars[j]

    password = ""
    for i in range(start - 1, start + length - 1):
       password += char_at_idx(i)

    print(password)
    