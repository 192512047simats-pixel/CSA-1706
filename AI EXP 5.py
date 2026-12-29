
from collections import deque

graph = {
    0: [1],
    1: [2, 3],
    2: [],
    3: [4, 8],
    4: [5, 6],
    5: [7],
    6: [],
    7: [],
    8: []
}

# BFS - Breadth First Search
def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

# DFS - Depth First Search
def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

print("BFS Traversal:")
bfs(0)

print("\nDFS Traversal:")
dfs(0, set())
print()

