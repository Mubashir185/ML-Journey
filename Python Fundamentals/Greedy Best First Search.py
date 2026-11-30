campus = {
    "Hostel": {"Cafeteria": 150, "Admin Block": 300},
    "Cafeteria": {"Academic Block": 200},
    "Admin Block": {"Academic Block": 120},
    "Academic Block": {"Library": 100},
    "Sports Complex": {"Academic Block": 180},  # Added extra location
    "Library": {},
}

heuristic = {
    "Hostel": 350,
    "Cafeteria": 260,
    "Admin Block": 150,
    "Academic Block": 90,
    "Sports Complex": 200,  # Added heuristic for extra location
    "Library": 0
}

def get_h(path):
    return heuristic[path[-1]]

def get_g(path):
    total = 0
    for i in range(len(path) - 1):
        current_node = path[i]
        next_node = path[i + 1]
        total += campus[current_node][next_node]
    return total

def gbfs(start, goal):
    frontier = [[start]]
    visited = []

    while len(frontier) > 0:
        frontier.sort(key=get_h)
        path = frontier.pop(0)
        node = path[-1]

        if node in visited:
            continue
        visited.append(node)

        if node == goal:
            return path

        for neighbour in campus[node]:
            new_path = path + [neighbour]
            frontier.append(new_path)

    return None

answer = gbfs("Hostel", "Library")
print("Path found by GBFS:", answer)
print("Total cost of this path:", get_g(answer))