import heapq
import math

def heuristic(a_coord, b_coord):
    (x1, y1) = a_coord
    (x2, y2) = b_coord
    return math.hypot(x2 - x1, y2 - y1)

def astar(graph, coords, start, goal):
    
    if start not in graph or goal not in graph:
        return {"path": [], "distance": 0, "visited_nodes": 0}

    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {start: None}
    g_score = {start: 0}
    visited = set()
    visited_count = 0

    while open_set:
        _, current = heapq.heappop(open_set)
        if current in visited:
            continue
        visited.add(current)
        visited_count += 1
        
        if current == goal:
            break

        for neighbor, weight in graph.get(current, []):
            tentative_g = g_score.get(current, float('inf')) + weight
            if tentative_g < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = tentative_g
                came_from[neighbor] = current
                f = tentative_g + heuristic(coords.get(neighbor, (0, 0)), coords.get(goal, (0, 0)))
                heapq.heappush(open_set, (f, neighbor))

    path = []
    cur = goal
    if cur not in came_from and cur != start:
        return {"path": [], "distance": 0, "visited_nodes": visited_count}
    while cur is not None:
        path.append(cur)
        cur = came_from.get(cur)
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

if __name__ == "__main__":
    from kampus_verisi import get_graph, get_coords
    g = get_graph()
    coords = get_coords()
    print(astar(g, coords, "On Giriş", "Rektorluk"))