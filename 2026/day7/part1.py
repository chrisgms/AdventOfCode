from functools import cache

file = "./example1.txt"
file = "./input1.txt"

with open(file) as f:
    locations = {}
    for l in f.readlines():
        data = l.strip().split(" ")
        if "from" in data:
            dx,dy = map(int, data[2].split(","))
            locations[data[0]] = {"type": "relative", "dx": dx, "dy": dy, "point": data[-1]}
        elif "between" in data:
            locations[data[0]] = {"type": "between", "a": data[-3], "b": data[-1]}
        else:
            x,y = map(int,data[-1].split(","))
            locations[data[0]] = {"type": "static", "x": x, "y": y}
    
    @cache
    def get_coordinates(point):
        location = locations[point]
        if location["type"] == "static":
            return location["x"], location["y"]
        if location["type"] == "between":
            x1, y1 = get_coordinates(location["a"])
            x2, y2 = get_coordinates(location["b"])
            return (x1+x2)//2, (y1+y2)//2
        
        x1, y1 = get_coordinates(location["point"])
        return x1 + location["dx"], y1 + location["dy"]

    print(get_coordinates("SHOVEL"))
        
