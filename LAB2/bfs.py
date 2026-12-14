from collections import deque
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))
graph = {}
for i in range(n):
    graph[i] = []
print("Enter edges:")
for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
start = int(input("Enter starting vertex: "))
visited = set()
q = deque()
q.append(start)
visited.add(start)
print("BFS Traversal:")
while q:
    node = q.popleft()
    print(node, end=" ")
    for i in graph[node]:
        if i not in visited:
            visited.add(i)
            q.append(i)