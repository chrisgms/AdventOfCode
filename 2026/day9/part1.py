file = "./example1.txt"
# file = "./input1.txt"

# def in_range(grid, x, y):
#     return 0 <= y < len(grid) and 0 <= x < len(grid[0])

# def print_grid(grid):
#     joined = ["".join(row) for row in grid]
#     print("\n".join(joined))

# DIRS = {
#     "UP": (0, -1),
#     "DOWN": (0, 1),
#     "LEFT": (-1, 0),
#     "RIGHT": (1, 0),
# }

# with open(file) as f:
#     grid = [list(l.strip()) for l in f.readlines()]

#     while True:
#         diffed = False
        
#         for y in range(len(grid)):
#             for x in range(len(grid[y])):
#                 if grid[y][x] != ".": continue

                
#                 right_valid = False
#                 if in_range(grid, x+1, y) and grid[y][x+1] in ["-", ".", "J", "7"]:
#                     right_valid = True

#                 left_valid = False
#                 if in_range(grid, x-1, y) and grid[y][x-1] in ["-", ".", "L", "F"]:
#                     left_valid = True

#                 up_valid = False
#                 if in_range(grid, x, y-1) and grid[y-1][x] in ["|", ".", "F", "7"]:
#                     up_valid = True

#                 down_valid = False
#                 if in_range(grid, x, y+1) and grid[y+1][x] in ["|", ".", "J", "L"]:
#                     down_valid = True


#                 print(x, y, right_valid, left_valid, up_valid, down_valid, len(list(filter(lambda x: x, [right_valid, left_valid, up_valid, right_valid]))))
#                 if len(list(filter(lambda x: x is True, [right_valid, left_valid, up_valid, down_valid]))) != 2: continue
                

#                 if right_valid and down_valid: grid[y][x] = "F"
#                 elif right_valid and up_valid: grid[y][x] = "L" 
#                 elif left_valid and up_valid: grid[y][x] = "J"
#                 elif left_valid and down_valid: grid[y][x] = "7"
#                 elif right_valid: grid[y][x] = "-"
#                 else: grid[y][x] = "|"

#                 print_grid(grid)

#                 diffed = True

#         print(diffed)
#         if not diffed: break

#     for row in grid: print(row)


D = {1, -1, 1j, -1j}
T = {"#":set(), ".":D, "|":{1j,-1j}, "-":{1,-1},
     "F":{1,1j}, "7":{-1,1j}, "L":{1,-1j}, "J":{-1,-1j}}
C = [(T[e],n) for e, n in zip("|-F7LJ", [2, 3, 5, 7, 11, 13])]

grid = {x + y*1j: T[e] for y, r in enumerate(open("input1.txt"))
                       for x, e in enumerate(r.strip())}

for part in (1, 2):
    old = {}
    while old != grid:
        old = grid.copy()
        for p, ds in grid.items():
            if len(ds) <= 2: continue
            np = {d for d in ds if -d in grid.get(p+d, ())}
            nk = {d for d in np if len(grid[p+d]) == 2}

            if len(nk) == 2: np = nk
            elif part == 2 and len(nk) == 1 and len(np) > 2:
                f, b = p + next(iter(nk)), p
                while len(grid[f]) == 2:
                    f, b = f + next(iter(grid[f]-{b-f})), f
                np.discard(f - p)
            grid[p] = np
                    
    print(int(sum(cost * (1 + 1000*p.real + p.imag)
              for p, ds in grid.items()
              for dirs, cost in C if ds == dirs)))