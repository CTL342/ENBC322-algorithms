# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Homework 6
# 11/23/2025

# Graph Representation
from collections import defaultdict
from queue import PriorityQueue

g = defaultdict(defaultdict)
g['A']['B'] = 4; g['A']['C'] = 1; g['A']['D'] = 7
g['B']['E'] = 1; g['B']['F'] = 3
g['C']['G'] = 2
g['E']['F'] = 1
g['G']['D'] = 4

# Dijkstra's Algorithm
def shortest_path_dijkstra(graph, root):
    all_nodes = set(graph.keys())
    for nodes in graph.values():
        all_nodes.update(nodes.keys())

    distances = {node: float('inf') for node in all_nodes}
    distances[root] = 0
    
    pq = PriorityQueue()
    pq.put((0, root))

    while not pq.empty():
        current_dist, current_node = pq.get()

        if current_dist > distances[current_node]:
            continue

        for new_node, dist in graph[current_node].items():
            new_dist = current_dist + dist

            if new_dist < distances[new_node]:
                distances[new_node] = new_dist
                pq.put((new_dist, new_node))

    return distances

print(shortest_path_dijkstra(graph=g, root='A'))