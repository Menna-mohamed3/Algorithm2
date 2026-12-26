import heapq

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def search(grid, start, goal, use_astar=True):
    """Run UCS (use_astar=False) or A* (use_astar=True) on a 2D grid."""
    rows, cols = len(grid), len(grid[0])
    pq = [(0, 0, start)]  # (f_score, g_score, node)
    came_from = {start: None}
    cost_so_far = {start: 0}
    expanded = 0

    while pq:
        _, g, current = heapq.heappop(pq)
        expanded += 1

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1], expanded

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = current[0] + dr, current[1] + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                new_cost = g + 1
                nxt = (nr, nc)
                if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                    cost_so_far[nxt] = new_cost
                    h = manhattan(nxt, goal) if use_astar else 0
                    heapq.heappush(pq, (new_cost + h, new_cost, nxt))
                    came_from[nxt] = current

    return None, expanded

if __name__ == "__main__":
    # 0 = free cell, 1 = wall
    grid = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 1, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0],
    ]
    start, goal = (2, 0), (2, 6)

    ucs_path, ucs_exp = search(grid, start, goal, use_astar=False)
    astar_path, astar_exp = search(grid, start, goal, use_astar=True)

    print(f"UCS -> path length: {len(ucs_path) - 1}, cells expanded: {ucs_exp}")
    print(f"A*  -> path length: {len(astar_path) - 1}, cells expanded: {astar_exp}")
