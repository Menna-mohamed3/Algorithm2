import heapq

def shortest_metro_route(graph, start, goal):
    """Find shortest travel time and path using Dijkstra's algorithm."""
    pq = [(0, start)]
    distances = {station: float("inf") for station in graph}
    distances[start] = 0
    previous = {station: None for station in graph}

    while pq:
        curr_time, curr_station = heapq.heappop(pq)
        if curr_time > distances[curr_station]:
            continue
        if curr_station == goal:
            break

        for neighbor, travel_time in graph[curr_station]:
            new_time = curr_time + travel_time
            if new_time < distances[neighbor]:
                distances[neighbor] = new_time
                previous[neighbor] = curr_station
                heapq.heappush(pq, (new_time, neighbor))

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = previous[node]
    return path[::-1], distances[goal]

if __name__ == "__main__":
    # Sample subset of Cairo Metro stations (time in minutes)
    metro = {
        "Shobra": [("Massara", 3)],
        "Massara": [("Shobra", 3), ("Al-Shohadaa", 3)],
        "Al-Shohadaa": [("Massara", 3), ("Orabi", 2), ("Attaba", 3)],
        "Orabi": [("Al-Shohadaa", 2), ("Nasser", 2)],
        "Attaba": [("Al-Shohadaa", 3), ("Nasser", 2), ("Mohamed Naguib", 2)],
        "Nasser": [("Orabi", 2), ("Attaba", 2), ("Sadat", 3)],
        "Mohamed Naguib": [("Attaba", 2), ("Sadat", 2)],
        "Sadat": [("Nasser", 3), ("Mohamed Naguib", 2), ("Opera", 3)],
        "Opera": [("Sadat", 3), ("Dokki", 4)],
        "Dokki": [("Opera", 4)],
    }

    path, total_time = shortest_metro_route(metro, "Shobra", "Dokki")
    print(f"Shortest route ({total_time} min):")
    print(" -> ".join(path))
