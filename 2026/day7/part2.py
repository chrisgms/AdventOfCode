import z3

file = "./example1.txt"
file = "./input1.txt"


with open(file) as f:
    
    variables = {}
    s = z3.Solver()

    def get_or_set_variable(point):
        if point not in variables:
            variables[point] = (z3.Real(f"{point}_x"), z3.Real(f"{point}_y"))
        return variables[point]
        

    for l in f.readlines():
        data = l.strip().split(" ")
        point = data[0]
        if "from" in data:
            dx,dy = map(int, data[2].split(","))
            vx, vy = get_or_set_variable(point)
            vx2, vy2 = get_or_set_variable(data[-1])
            s.add(vx2 + dx == vx)
            s.add(vy2 + dy == vy)
        elif "between" in data:
            vx, vy = get_or_set_variable(point)
            vx2, vy2 = get_or_set_variable(data[-3])
            vx3, vy3 = get_or_set_variable(data[-1])
            s.add((vx2 + vx3) / 2 == vx)
            s.add((vy2 + vy3) / 2 == vy)
        else:
            x,y = map(int,data[-1].split(","))
            vx, vy = get_or_set_variable(point)
            s.add(vx == x)
            s.add(vy == y)

    print(s.check())
    m = s.model()
    vx, vy = get_or_set_variable("X")
    x = m.eval(vx)
    y = m.eval(vy)
    print(x, y)


    
    
        
