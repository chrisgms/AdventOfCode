import heapq

file = "./example1.txt"
file = "./input1.txt"

def dijkstra(rmap, start):
    distances = {coord: float('inf') for coord in rmap}
    distances[start] = 0

    queue = [(0, start)]
    
    while len(queue):
        dist, coord = heapq.heappop(queue)

        if rmap[coord] == "S":
            return dist

        if dist > distances[coord]: continue

        for dx, dy in [(0,1), (0, -1), (-1, 0), (1, 0)]:
            x, y = coord
            next = (x + dx, y + dy)
            if next in rmap and rmap[next] != "#" and dist + 1 < distances[next]:
                distances[next] = dist + 1
                heapq.heappush(queue, (dist + 1, next))
                

with open(file) as f:
    regions = f.read().split("\n\n")

    region_maps = []
    for region in regions:
        region = region.split("\n")
        rmap = {}
        for y in range(len(region)):
            for x in range(len(region[y])):
                rmap[(x, y)] = region[y][x]
        region_maps.append(rmap)

    product = 1
    for rmap in region_maps:
        total_dist = 0
        for coord in rmap:
            if rmap[coord] != "@": continue
            total_dist += dijkstra(rmap, coord)
        product *= total_dist
    
    print(product)
                
                
