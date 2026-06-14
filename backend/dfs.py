def dfs_route(graph, start, goal):

    if start not in graph or goal not in graph:
        return {"path": [], "distance": 0, "visited_nodes": 0}
        
    visited = set()
    exploration_counter = [0] 
    
    def dfs_recursive(current, target, path_acc, distance_acc):
        if current == target:
            return path_acc + [current], distance_acc
            
        visited.add(current)
        exploration_counter[0] += 1

        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                result_path, result_dist = dfs_recursive(
                    neighbor, 
                    target, 
                    path_acc + [current], 
                    distance_acc + weight
                )
                if result_path is not None:
                    return result_path, result_dist
                        
        return None, 0

    final_path, total_distance = dfs_recursive(start, goal, [], 0)
    

    actual_visits = exploration_counter[0] + (1 if final_path else 0)

    return {
        "path": final_path if final_path else [],
        "distance": total_distance,
        "visited_nodes": actual_visits
    }

if __name__ == "__main__":
    from kampus_verisi import get_graph
    g = get_graph()
    print(dfs_route(g, "On Giriş", "Rektorluk"))