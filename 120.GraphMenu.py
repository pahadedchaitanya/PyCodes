from DataStructures.Graph import Graph

g = Graph()

g.addVertex("A")
g.addVertex("B")
g.addVertex("C")
g.addVertex("D")
g.addVertex("E")

#g.printGraph()

g.addEdge("A", "B")
g.addEdge("A", "C")
g.addEdge("A", "D")
g.addEdge("B", "A")
g.addEdge("B", "E")
g.addEdge("C", "A")
g.addEdge("C", "D")
g.addEdge("D", "A")
g.addEdge("D", "C")
g.addEdge("D", "E")
g.addEdge("E", "B")
g.addEdge("E", "D")

g.printGraph()
