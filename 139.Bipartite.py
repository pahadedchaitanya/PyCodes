from collections import deque

class Graph:
    def __init__(self, connections: dict):
        if self.graph_validity(connections):
            self.graphlist = self.typecast(connections)

            if self.isBipartite(self.graphlist):
                print("The graph is bipartite.")
            else:
                print("The graph is not bipartite.")
        else:
            print("The graph is not valid.")

    def graph_validity(self, graph: dict) -> bool:
        n = len(graph)

        return all(
            type(node) is int and 0 <= node < n
            and isinstance(neighbors, (list, set))
            and all(
                type(neighbor) is int and 0 <= neighbor < n
                and neighbor != node
                for neighbor in neighbors
            )
            for node, neighbors in graph.items()
        )

    def typecast(self, connections: dict) -> list[list[int]]:
        graphlist = []

        for key in connections.keys():
            graphlist.append(connections[key])

        return graphlist

    def isBipartite(self, graph: list[list[int]]) -> bool:
        color = [-1] * len(graph)

        for i in range(len(graph)):
            if color[i] != -1:
                continue
            queue = deque([i])
            color[i] = 0

            while queue:
                node = queue.popleft()

                for neighbor in graph[node]:
                    if color[neighbor] == -1:
                        color[neighbor] = 1 - color[node]
                        queue.append(neighbor)
                    elif color[neighbor] == color[node]:
                        return False

        return True

class Main:
    def __init__(self):
        self.graph = {}
        self.main()

    def main(self):
        print("Instruction: All node values must be integers only.")
        nodes = int(input("Enter the no of Nodes in the graph: "))
        for i in range(nodes):
            self.graph[i] = set(map
                (int, input(f"Enter the adjacent nodes for node {i}: "
                    ).split()))

        Graph(self.graph)

Main()