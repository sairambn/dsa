# ============================================================
# File: 03_dfs.py
# Topic: Depth First Search (DFS)
# ============================================================

def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()

    visited.add(node)
    print(node, end=" ")

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

print("DFS starting from 0:")
dfs(graph, 0)
print()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain DFS (Depth First Search) in simple language.
Use the code in 03_dfs.py.

Also cover:
1. Why do we use recursion (or stack) in DFS?
2. Order of visiting nodes
3. Time and space complexity
4. Applications of DFS
5. Iterative DFS using stack
6. Difference between BFS and DFS with examples
"""
