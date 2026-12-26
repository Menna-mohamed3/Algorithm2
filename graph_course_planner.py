from collections import defaultdict, deque

def plan_courses(num_courses, prerequisites, course_names=None):
    """
    Return a valid course order using Kahn's Topological Sort.
    prerequisites: list of (course, prereq) meaning prereq must come before course.
    """
    graph = defaultdict(list)
    in_degree = {i: 0 for i in range(num_courses)}

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    queue = deque([node for node in in_degree if in_degree[node] == 0])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != num_courses:
        return None  # Cycle detected

    if course_names:
        return [course_names[i] for i in order]
    return order

if __name__ == "__main__":
    names = {
        0: "Intro to CS",
        1: "Data Structures",
        2: "Algorithms",
        3: "Databases",
        4: "Machine Learning",
    }
    prereqs = [(1, 0), (2, 1), (3, 1), (4, 2), (4, 3)]

    result = plan_courses(5, prereqs, names)
    if result:
        print("Valid Study Order:")
        print(" -> ".join(result))
    else:
        print("Error: Circular dependency detected!")
