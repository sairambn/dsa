# ============================================================
# File: 01_adjacency_list.py
# Topic: Graph representation using Adjacency List
# ============================================================

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append(v)
        self.graph[v].append(u)   # undirected graph

    def print_graph(self):
        for node in self.graph:
            print(node, "->", self.graph[node])

g = Graph()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(2, 3)

g.print_graph()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Graph representation using Adjacency List.
Use the code in 01_adjacency_list.py.

Also cover:
1. Difference between directed and undirected graph
2. Adjacency List vs Adjacency Matrix (pros and cons)
3. Time and space complexity of adjacency list
4. How to represent weighted graphs
5. Common graph problems
"""
