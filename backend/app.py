import math
import os
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder='../frontend/static')

CAMPUS_GRAPH = {
    "OnGiris": {"Merdiven": 30, "KAYUZEM": 120},
    "Merdiven": {"OnGiris": 30, "UBF": 20},
    "UBF": {"Merdiven": 20, "KesisimA": 250},
    "KAYUZEM": {"OnGiris": 120, "KonferansSalonu": 90, "KesisimA": 70},
    "KonferansSalonu": {"KAYUZEM": 90, "KesisimA": 20},
    "SosyalBilimler": {"KesisimA": 50, "Fontaine": 20, "Otopark1": 60, "ArkaGiris": 40},
    "Fontaine": {"SosyalBilimler": 20, "KesisimA": 20, "Rektorluk": 40},
    "KesisimA": {"UBF": 250, "KAYUZEM": 70, "KonferansSalonu": 20, "Fontaine": 20, "Rektorluk": 30, "SosyalBilimler": 50},
    "Rektorluk": {"KesisimA": 30, "Fontaine": 40, "KesisimB": 40, "Kantin": 60, "TeknikBilimler": 50},
    "KesisimB": {"Rektorluk": 40, "TeknikBilimler": 30, "Otopark1": 80},
    "Kantin": {"Rektorluk": 60, "SporSalon": 40},
    "SporSalon": {"Kantin": 40, "Basket": 20, "Tenis": 20},
    "Basket": {"SporSalon": 20},
    "Tenis": {"SporSalon": 20},
    "TeknikBilimler": {"Rektorluk": 50, "KesisimB": 30, "Otopark2": 40, "MuhendislikFakultesi": 40},
    "Otopark1": {"SosyalBilimler": 60, "KesisimB": 80, "Otopark2": 30},
    "Otopark2": {"TeknikBilimler": 40, "Otopark1": 30, "MuhendislikFakultesi": 40},
    "MuhendislikFakultesi": {"TeknikBilimler": 40, "Otopark2": 40, "ArkaGiris": 50},
    "ArkaGiris": {"SosyalBilimler": 40, "MuhendislikFakultesi": 50}
}

CAMPUS_POSITIONS = {
    "OnGiris": (150, 100), "Merdiven": (250, 150), "UBF": (350, 130),
    "KAYUZEM": (500, 90), "KonferansSalonu": (650, 120), "SosyalBilimler": (750, 320),
    "Fontaine": (600, 350), "KesisimA": (430, 220), "Rektorluk": (470, 420),
    "KesisimB": (670, 500), "Kantin": (300, 360), "SporSalon": (170, 330),
    "Basket": (110, 500), "Tenis": (240, 560), "TeknikBilimler": (620, 590),
    "Otopark1": (850, 410), "Otopark2": (850, 640), "MuhendislikFakultesi": (400, 600),
    "ArkaGiris": (800, 240)
}

def get_heuristic(node, target):
    x1, y1 = CAMPUS_POSITIONS[node]
    x2, y2 = CAMPUS_POSITIONS[target]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

def run_astar(start, target):
    open_set = {start}
    came_from = {}
    g_score = {node: float('inf') for node in CAMPUS_GRAPH}
    g_score[start] = 0
    f_score = {node: float('inf') for node in CAMPUS_GRAPH}
    f_score[start] = get_heuristic(start, target)
    closed_set = set()

    while open_set:
        current = min(open_set, key=lambda node: f_score[node])
        open_set.remove(current)
        closed_set.add(current)
        
        if current == target:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, g_score[target], len(closed_set)
            
        for neighbor, weight in CAMPUS_GRAPH[current].items():
            if neighbor in closed_set:
                continue
            tentative_g = g_score[current] + weight
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = g_score[neighbor] + get_heuristic(neighbor, target)
                open_set.add(neighbor)
                
    return [], 0, len(closed_set)

def run_bfs(start, target):
    queue = [(start, [start])]
    visited = {start}
    nodes_count = 0
    
    while queue:
        current, path = queue.pop(0)
        nodes_count += 1
        
        if current == target:
            distance = sum(CAMPUS_GRAPH[path[i]][path[i+1]] for i in range(len(path)-1))
            return path, distance, nodes_count
            
        for neighbor in CAMPUS_GRAPH[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return [], 0, nodes_count

def run_dfs(start, target):
    stack = [(start, [start])]
    visited = set()
    nodes_count = 0
    
    while stack:
        current, path = stack.pop()
        
        if current in visited:
            continue
            
        visited.add(current)
        nodes_count += 1
        
        if current == target:
            distance = sum(CAMPUS_GRAPH[path[i]][path[i+1]] for i in range(len(path)-1))
            return path, distance, nodes_count
            
        # Inversion de l'ordre d'insertion pour forcer le DFS à suivre les branches profondes alternatives
        for neighbor in sorted(CAMPUS_GRAPH[current].keys(), reverse=True):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
                
    return [], 0, nodes_count

@app.route('/')
def index():
    return send_from_directory(os.path.join(os.path.dirname(__file__), '../frontend'), 'index.html')

@app.route('/api/navigate', methods=['POST'])
def navigate():
    data = request.json
    start = data.get('start')
    target = data.get('target')
    
    a_path, a_dist, a_nodes = run_astar(start, target)
    b_path, b_dist, b_nodes = run_bfs(start, target)
    d_path, d_dist, d_nodes = run_dfs(start, target)
    
    return jsonify({
        "astar": {"path": a_path, "distance": a_dist, "nodes": a_nodes},
        "bfs": {"path": b_path, "distance": b_dist, "nodes": b_nodes},
        "dfs": {"path": d_path, "distance": d_dist, "nodes": d_nodes}
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)