import math

file = "./example1.txt"
# file = "./input1.txt"

def can_produce_barcode(barcode: str, substring: str) -> bool:
    if substring == "":
        return False
    barcode_size = len(barcode)
    substring_size = len(substring)
    test_barcode = (substring * (math.ceil(barcode_size / substring_size)))[:barcode_size]
    for i in range(barcode_size):
        if test_barcode[i] != barcode[i] and barcode[i] != "?":
            return False
    return True

def find_substring(barcode: str) -> str:    
    potential_substrings = [""]
    while potential_substrings:
        substring = potential_substrings.pop(0)
        if can_produce_barcode(barcode, substring):
            return substring
        if barcode[len(substring)] == "?":
            for color in "roygbv":
                potential_substrings.append(substring + color)
        else:
            potential_substrings.append(substring + barcode[len(substring)])
    
    
    return min(potential_substrings, key=len)


with open(file) as f:
    barcodes = [line.strip() for line in f.readlines()]
    barcodes = ["".join(barcodes)]
    instructions = 0
    for barcode in barcodes:
        substring = find_substring(barcode)
        instructions += len(substring)
    print(instructions)