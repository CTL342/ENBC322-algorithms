# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Project
# 12/03/2025

import folium
import itertools
import time
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut
from haversine import haversine, Unit
from collections import defaultdict
from queue import PriorityQueue

# --- Configuration ---
DISTANCE_THRESHOLD_MILES = 30
OUTPUT_FILE = "maryland_city_graph.html"

# --- Data Structures (As you requested) ---
# 1. For Nodes: Stores coordinates for each city
city_coords = {}
# 2. For Edges: Your adjacency list
graph = defaultdict(defaultdict)

# --- List of Cities ---
cities = [
    "Baltimore", "Columbia", "Germantown", "Waldorf", "Silver Spring", "Frederick",
    "Ellicott City", "Glen Burnie", "Gaithersburg", "Bethesda", "Rockville", "Dundalk",
    "Towson", "Bowie", "Bel Air South", "Severn", "Wheaton", "North Bethesda",
    "Potomac", "Catonsville", "Hagerstown", "Odenton", "Annapolis", "Essex",
    "Woodlawn", "Severna Park", "Clinton", "Olney", "Owings Mills", "College Park",
    "Pikesville", "Randallstown", "Salisbury", "Middle River", "Pasadena", "Laurel",
    "Crofton", "Reisterstown", "Greenbelt", "Fort Washington", "Westminster",
    "Hyattsville", "Cumberland", "Easton", "Beltsville", "Elkton", "Aberdeen",
    "Havre de Grace", "Takoma Park", "Damascus", "St. Charles", "Suitland",
    "Landover", "Edgewood", "Arnold", "Perry Hall", "Cockeysville", "Bel Air North"
]

print(f"--- Part 1.1: Data Processing ---")
print(f"Attempting to geocode {len(cities)} cities...")

# --- Part 1: Populate Node List (city_coords) ---
geolocator = Nominatim(user_agent="maryland_graph_app", timeout=5)
for city in cities:
    try:
        location = geolocator.geocode(city + ", MD")
        if location:
            city_coords[city] = (location.latitude, location.longitude)
        else:
            print(f"Warning: Could not find coordinates for {city}")
        time.sleep(1)
    except GeocoderTimedOut:
        print(f"Error: Geocoder timed out for {city}")

print(f"Found coordinates for {len(city_coords)} cities.")
print("Calculating distances and building adjacency list...")

# --- Part 2: Build Adjacency List (adjacency_list) ---
for city1, city2 in itertools.combinations(city_coords.keys(), 2):
    coords1 = city_coords[city1]
    coords2 = city_coords[city2]
    
    dist = haversine(coords1, coords2, unit=Unit.MILES)
    
    if dist <= DISTANCE_THRESHOLD_MILES:
        dist_rounded = round(dist, 2)
        
        # Add the connection in both directions
        graph[city1][city2] = dist_rounded
        graph[city2][city1] = dist_rounded

print(f"Found {len(graph)} cities with connections.")

# --- Part 3: Render the Map (Presentation) ---
print("\n--- Part 1.2: Map Presentation ---")
print("Creating interactive map from data structures...")

m = folium.Map(location=[39.0, -76.6], zoom_start=8)

# 1. Add all cities as markers (from city_coords)
for city, coords in city_coords.items():
    folium.Marker(
        location=coords,
        popup=city,
        tooltip=city
    ).add_to(m)

# 2. Add all connections as lines (from adjacency_list)
#    We need to keep track of edges we've already drawn
#    to avoid drawing A->B and B->A.
drawn_edges = set()

for city1, neighbors in graph.items():
    coords1 = city_coords[city1] # Get coords for the "from" city
    
    for city2, distance in neighbors.items():
        
        # Create a unique, sorted identifier for the edge
        edge_pair = tuple(sorted((city1, city2)))
        
        # If we haven't drawn this edge yet, draw it
        if edge_pair not in drawn_edges:
            coords2 = city_coords[city2] # Get coords for the "to" city
            
            # Create popup text
            popup_text = f"<b>{city1} to {city2}</b><br>{distance} miles"

            # Add the line to the map
            folium.PolyLine(
                locations=[coords1, coords2],
                color="blue",
                weight=2,
                opacity=0.5,
                popup=popup_text
            ).add_to(m)
            
            # Mark this edge as drawn
            drawn_edges.add(edge_pair)

# 3. Save the map
m.save(OUTPUT_FILE)

print(f"*** Success! Map saved to {OUTPUT_FILE} ***")
print("\n", "")

print(f"\n--- Part 2: Dijkstra's Shortest Path ---")
print(f"Attempting to find shortest path...")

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

print("\nShortest Distance from Rockville to Every Other City in Maryland:\n", shortest_path_dijkstra(graph, 'Rockville'))

print(f"\n--- Part 3: A*---")
print(f"Attempting to find shortest path...")

def heuristic(city1, city2, city_coords):
    if city1 in city_coords and city2 in city_coords:
        coords1 = city_coords[city1]
        coords2 = city_coords[city2]
        # Haversine function used to find the an accurate distance between two geocoordinates
        return haversine(coords1, coords2, unit=Unit.MILES)
    return float('inf')

def shortest_path_a_star(graph, start, end):
    all_nodes = set(graph.keys())
    for nodes in graph.values():
        all_nodes.update(nodes.keys())
    
    g_score = {node: float('inf') for node in all_nodes}
    g_score[start] = 0
    
    f_score = {node: float('inf') for node in all_nodes}
    f_score[start] = heuristic(start, end, city_coords)

    predecessors = {node: None for node in all_nodes}

    pq = PriorityQueue()
    pq.put((f_score[start], start))

    while not pq.empty():
        current_f_score, current_node = pq.get()
        
        if current_node == end:
            return g_score, predecessors
        
        if current_f_score > f_score[current_node]:
            continue

        for new_node, new_dist in graph[current_node].items():
            temp_g_score = g_score[current_node] + new_dist
            
            if temp_g_score < g_score[new_node]:
                g_score[new_node] = temp_g_score
                predecessors[new_node] = current_node
                
                h_score = heuristic(new_node, end, city_coords)
                new_f_score = temp_g_score + h_score
                f_score[new_node] = new_f_score

                pq.put((new_f_score, new_node))

    # If target is unreachable            
    return g_score, predecessors

# Helper function to reconstruct the path
def reconstruct_path(predecessors, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = predecessors.get(current) 
    return path[::-1]

START_CITY = "Hagerstown"
END_CITY = "Easton"

scores, predecessors = shortest_path_a_star(graph, START_CITY, END_CITY)
final_distance = scores.get(END_CITY, float('inf'))
final_path = reconstruct_path(predecessors, END_CITY)

print(f"\nShortest Distance from {START_CITY} to {END_CITY}:")
print(f"Distance: {final_distance:.2f}")
print("Path:", " -> ".join(final_path))