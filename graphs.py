# Graphs


# Implement Graph Using Adjacency List
class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, first, second):
        """Add an undirected edge between two vertices."""
        self.add_vertex(first)
        self.add_vertex(second)

        self.adjacency_list[first].append(second)
        self.adjacency_list[second].append(first)

    # Perform Breadth-First Search (BFS)
    def bfs(self, start):
        if start not in self.adjacency_list:
            return []

        visited = {start}
        queue = [start]
        order = []

        while queue:
            vertex = queue.pop(0)
            order.append(vertex)

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    # Perform Depth-First Search (DFS)
    def dfs(self, start):
        if start not in self.adjacency_list:
            return []

        visited = set()
        order = []

        def visit(vertex):
            visited.add(vertex)
            order.append(vertex)

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visit(neighbor)

        visit(start)
        return order

    # Detect a Cycle in an Undirected Graph
    def has_cycle(self):
        visited = set()

        def visit(vertex, parent):
            visited.add(vertex)

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    if visit(neighbor, vertex):
                        return True
                elif neighbor != parent:
                    return True

            return False

        for vertex in self.adjacency_list:
            if vertex not in visited:
                if visit(vertex, None):
                    return True

        return False

    # Find the Shortest Path in an Unweighted Graph
    def shortest_path(self, start, destination):
        if start not in self.adjacency_list:
            return None
        if destination not in self.adjacency_list:
            return None

        queue = [start]
        previous = {start: None}

        while queue:
            vertex = queue.pop(0)

            if vertex == destination:
                break

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in previous:
                    previous[neighbor] = vertex
                    queue.append(neighbor)

        if destination not in previous:
            return None

        path = []
        current = destination

        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()
        return path


# Example usage
if __name__ == "__main__":
    graph = Graph()

    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.add_edge("B", "D")
    graph.add_edge("C", "D")
    graph.add_edge("D", "E")

    print("Adjacency list:", graph.adjacency_list)
    print("BFS from A:", graph.bfs("A"))
    print("DFS from A:", graph.dfs("A"))
    print("Contains a cycle:", graph.has_cycle())
    print("Shortest path from A to E:", graph.shortest_path("A", "E"))