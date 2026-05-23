"""Find shortest paths in a weighted graph using Dijkstra's algorithm with a binary heap."""

import heapq

graph = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8, "E": 10},
    "D": {"B": 5, "C": 8, "E": 2},
    "E": {"C": 10, "D": 2}
}

def dijkstra(graph, start):
    # Initialize shortest distances to infinity for all vertices
    shortest_paths = {vertex: float('infinity') for vertex in graph}

    # Distance to the starting vertex is always 0
    distance_to_start = 0
    shortest_paths[start] = distance_to_start

    priority_queue = [(distance_to_start, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > shortest_paths[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            if distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return shortest_paths

if __name__ == "__main__":
    start_vertex = "A"
    result = dijkstra(graph, start_vertex)

    print(f"Shortest paths from vertex {start_vertex}:")
    print(result)