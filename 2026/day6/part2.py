from collections import defaultdict
import networkx as nx
from networkx.drawing.nx_pydot import write_dot
import json
import math


file = "./example1.txt"
file = "./input1.txt"


with open(file) as f:
    connections = defaultdict(set)
    G = nx.Graph()

    for l in f.readlines():
        l = l.strip()
        source, destinations = l.split("-")
        for dest in destinations.split(","):
            connections[source].add(dest)
            connections[dest].add(source)
            G.add_edge(source, dest)

    edges = []
    for source in connections:
        if len(connections[source]) == 2:
            edges.append(source)
    
    points = {
        "1": (47,30),
        "2": (29,59),
        "3": (56,35)
    }

    def bfs(start):
        queue = [(start, 0)]
        seen = set(start)
        while len(queue):
            node, dist = queue.pop(0)
            if node == "2026":
                return dist

            for neighbor in connections[node]:
                if neighbor not in seen:
                    queue.append((neighbor, dist + 1))
                    seen.add(neighbor)

    
    distances = []
    for point in points:
        distances.append((point, bfs(point)))


    
    potential_locations = None
    for point, distance in distances:
        locations = set()
        x, y = points[point]
        for i in range(distance+1):
            dx = i
            dy = distance - i
            locations.add((x+dx, y+dy))
            locations.add((x+dx, y-dy))
            locations.add((x-dx, y+dy))
            locations.add((x-dx, y-dy))
        if not potential_locations: potential_locations = locations
        else: potential_locations.intersection_update(locations)

    print(potential_locations)
    
