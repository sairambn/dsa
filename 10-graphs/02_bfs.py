# ============================================================
# File: 02_bfs.py
# Topic: Breadth First Search (BFS)
# ============================================================

from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

print("BFS starting from 0:")
bfs(graph, 0)
print()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain BFS (Breadth First Search) in simple language.
Use the code in 02_bfs.py.

Also explain:
1. Why do we use a queue in BFS?
2. What is the order of visiting nodes?
3. Time and space complexity
4. Applications of BFS (shortest path in unweighted graph etc.)
5. Difference between BFS and DFS
"""
