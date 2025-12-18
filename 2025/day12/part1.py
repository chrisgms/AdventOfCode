file = "./example1.txt"
file = "./input1.txt"

import re

with open(file) as f:
    spaces = f.read().split("\n\n")[-1].split("\n")
    spaces = [list(map(int,re.findall("\d+", space))) for space in spaces]
    
    res = 0
    for w, h, *gifts in spaces:
        area = w * h
        total_gifts = sum(gifts)
        gift_area = total_gifts * 3 * 3
        if area >= gift_area: res += 1
    print(res)