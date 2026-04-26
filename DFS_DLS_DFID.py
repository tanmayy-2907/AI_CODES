
def get_graph():
    graph = {}
    edges = int(input("Enter no of edges: "))
    print("Enter edges [Ex: 'A B' for a path from A to B]")
    for _ in range(edges):
        u, v = input().split()
        graph.setdefault(u,[]).append(v)
        graph.setdefault(v,[])

    return graph

def dfs(graph, start, goal):
    openList = [start]
    closeList = []

    while openList:
        print(f"Open List: {openList} | Closed List: {closeList}")
        node = openList.pop()

        if node not in closeList:
            closeList.append(node)
            if node == goal:
                print(f"Goal Node found : {goal}")
                return

            for neighbour in reversed(graph.get(node, [])):
                if neighbour not in closeList and neighbour not in openList:
                    openList.append(neighbour)

    print("Goal Not Found!")

def dls(graph, start, goal, limit):
    openList = [(start, 0)] # node and its depth
    closeList = []

    while openList:
        print(f"Open List : {[n for n,d in openList]} | Closed List : {closeList}")

        node, depth = openList.pop()

        if node not in closeList:
            closeList.append(node)
            if node == goal:
                print(f"Goal Node Found : {node}")
                return True

            if depth < limit:
                for neighbour in reversed(graph.get(node, [])):
                    if neighbour not in closeList:
                        openList.append((neighbour, depth+1))

    print("Goal not Found within limit!")
    return False

def dfid(graph, start, goal, maxdepth):
    for depth in range(maxdepth + 1):
        print(f"Iteration Depth : {depth}")
        if dls(graph, start, goal, depth):
            return
    print("Goal not found at any depth!")


g = get_graph()
start = input("Enter Start Node: ")
goal = input("Enter Goal Node: ")
choice = input("Enter Choice: 1.DFS, 2.DLS, 3.DFID ")

if choice == '1':
    dfs(g, start, goal)
elif choice == '2':
    limit = int(input("Enter Limit: "))
    dls(g, start, goal, limit)
elif choice == '3':
    maxdepth = int(input("Enter Max Depth: "))
    dfid(g, start, goal, maxdepth)
