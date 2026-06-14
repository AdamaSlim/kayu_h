from collections import deque

def bfs(graph, start, goal):
  
    if start not in graph or goal not in graph:
        return {"path": [], "distance": 0, "visited_nodes": 0}

    if start == goal:
        return {"path": [start], "distance": 0, "visited_nodes": 1}

    queue = deque([start])
    visited = {start}
    parent = {start: None}
    
 
    visited_count = 1 
    found = False

    while queue:
        node = queue.popleft()
        
        for neighbor, _ in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                visited_count += 1 
                
                if neighbor == goal:
                    found = True
                    break
                queue.append(neighbor)
                
        if found:
            break

  
    path = []
    cur = goal
    if cur not in parent and cur != start:
        return {"path": [], "distance": 0, "visited_nodes": visited_count}
        
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()


    dist = 0
    for i in range(len(path) - 1):
        src = path[i]
        dst = path[i + 1]
        for n, w in graph.get(src, []):
            if n == dst:
                dist += w
                break

    return {"path": path, "distance": dist, "visited_nodes": visited_count}