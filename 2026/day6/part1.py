from collections import defaultdict
import math

file = "./example1.txt"
file = "./input1.txt"


with open(file) as f:
    connections = defaultdict(set)
    for l in f.readlines():
        l = l.strip()
        source, destinations = l.split("-")
        for dest in destinations.split(","):
            connections[source].add(dest)
            connections[dest].add(source)
    
    edges = []
    for source in connections:
        if len(connections[source]) == 2:
            edges.append(source)

    max_steps = int(math.sqrt(len(connections))) - 1
    
    def bfs(start):
        queue = [(start, 0)]
        seen = set(start)
        potential_nodes = set()
        while len(queue):
            node, dist = queue.pop(0)
            if dist > max_steps:
                return potential_nodes
            if dist == max_steps:
                potential_nodes.add(node)
                continue

            for neighbor in connections[node]:
                if neighbor not in seen:
                    queue.append((neighbor, dist + 1))
                    seen.add(neighbor)
        return potential_nodes

    
    middle = set(connections)
    for edge in edges:
        middle.intersection_update(bfs(edge))
    print(middle)