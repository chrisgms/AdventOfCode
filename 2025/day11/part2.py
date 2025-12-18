file = "./example2.txt"
file = "./input1.txt"

from functools import cache



with open(file) as f:
    graph = {}

    for line in f.readlines():
        node, edges = line.strip().split(": ")
        edges = edges.split(" ")

        graph[node] = edges

    @cache
    def num_paths(source, dest):
        if source == dest: return 1
        return sum(num_paths(nxt, dest) for nxt in graph.get(source, []))

    opt1 = num_paths("svr", "fft") * num_paths("fft", "dac") * num_paths("dac", "out")
    opt2 = num_paths("svr", "dac") * num_paths("dac", "fft") * num_paths("fft", "out")
    
    print(opt1 + opt2)
