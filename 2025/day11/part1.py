file = "./example1.txt"
file = "./input1.txt"

import networkx as nx

with open(file) as f:
    G = nx.DiGraph()

    for line in f.readlines():
        node, edges = line.strip().split(": ")
        edges = edges.split(" ")

        for e in edges:
            G.add_edge(node, e)


    paths = nx.all_simple_paths(G, source="you", target="out")
    print(len(list(paths)))