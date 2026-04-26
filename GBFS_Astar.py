import heapq


def get_heuristics(nodes):
    h = {}
    print(f"Enter heuristic value h(n) for each node: ")
    for _ in nodes:
        val = int(input(f"H(n) for {_}: "))
        h[_] = val

    return h

def greedy_bfs(graph, heuristics, start, goal):
    #open list stores h(n) and n
    openList = [(heuristics[start], start)]
    closeList = []

    while openList:
        print(f"Open List: {openList} | Close List: {closeList}")
        hval, node = heapq.heappop(openList)

        if node not in closeList:
            closeList.append(node)
            if node == goal:
                print(f"Goal Node Found: {node}")
                return

            for neighbour, cost in graph.get(node,[]):
                if neighbour not in closeList:
                    heapq.heappush(openList, (heuristics[neighbour], neighbour))

    print("Goal not Found! ")

def a_star(graph, heuristics, start, goal):
    #open list stores f(n), g(n) and node
    open_list = [(heuristics[start], 0, start)]
    close_list = []

    while open_list:
        print(f"Open List: {open_list} | Close List : {close_list}")

        fval, gval, node = heapq.heappop(open_list)
        if node not in close_list:
            close_list.append(node)
            if node == goal:
                print(f"Goal node found: {node} with cost {gval}")
                return

            for neighbour, cost in graph.get(node,[]):
                if neighbour not in close_list:
                    new_g = gval + cost #g(n) till now + current node g(n)
                    new_f = new_g + heuristics[neighbour] #f(n) = g(n) + h(n)
                    heapq.heappush(open_list, (new_f, new_g, neighbour))

    print("Goal Not Found!")

#INPUT
graph = {}
nodes = set()
edges = int(input("Enter no of edges: "))

print("Enter edges 'A B EdgeCost': ")
for _ in range(edges):
    u, v, cost = input().split()

    graph.setdefault(u,[]).append((v, int(cost)))
    graph.setdefault(v,[])
    nodes.update([u,v])

start = input("Enter start node: ")
goal = input("Enter goal node: ")
heuristics = get_heuristics(nodes) #Get H(n) value for each node

choice = input("Choose 1: GBFS, 2: A* -> ")
if choice == '1':
    greedy_bfs(graph, heuristics, start, goal)
else:
    a_star(graph, heuristics, start, goal)
