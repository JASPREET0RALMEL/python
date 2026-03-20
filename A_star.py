import heapq

def astar(graph, start, goal, heuristic):
    open_list = []
    heapq.heappush(open_list, (0,start))
    g_cost = {start: 0}
    parent = {start: None}
    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
                return path[::-1]
            
        for neighbour, cost in graph[current]: 
            tentative_g = g_cost[current] + cost

            if neighbour not in  g_cost or tentative_g < g_cost[neighbour]:
                g_cost[neighbour] = tentative_g
                f_cost = tentative_g + heuristic[neighbour]
                heapq.heappush(open_list, (f_cost, neighbour))
                parent[neighbour] = current

    return None

# Example usage
graph = {
    'A' : [('B', 1), ('C', 4)],
    'B' : [('A', 1), ('C', 2), ('D', 5)],
    'C' : [('A', 4), ('B', 2), ('D', 1)],
    'D' : [('B', 5), ('C', 1)]
}

heuristic = {
    'A' : 7,
    'B' : 6,
    'C' : 2,
    'D' : 0
}

path = astar(graph, 'A', 'D', heuristic)
print("Shortest Path: ", path) 