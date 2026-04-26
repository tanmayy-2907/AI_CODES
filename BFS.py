def bfs(graph, start, goal):
    openlist = [start]
    closelist = []

    while openlist:
        print(f"Open List : {openlist} | Close List : {closelist}")
        node = openlist.pop(0) # Queue behavior

        if node not in closelist:
            closelist.append(node)
            if node == goal:
                print(f"Goal Node Found! {node}")
                return

            for neighbour in graph.get(node,[]):
                if neighbour not in closelist and neighbour not in openlist:
                    openlist.append(neighbour)

    print("Goal Not Found!")



graph = {}
edges = int(input("Enter number of edges: "))
print("Enter edges (e.g., 'A B'):")
for _ in range(edges):
    u, v = input().split()
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, [])

start = input("Enter start node: ")
goal = input("Enter goal node: ")
bfs(graph, start, goal)