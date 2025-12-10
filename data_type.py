class Graph:
    def __init__(self, n = 0, adjency_mat = None, adjency_lst = None):
        if adjency_mat is not None:
            self.from_adj_mat(adjency_mat)
        elif adjency_lst is not None:
            self.from_adj_lst(adjency_lst)
        else:
            self.n = n
            self.adj_lst = {i: [] for i in range(n)}
            self.adj_mat = [[0] * n for _ in range(n)]

    def add_vertex(self):
        self.n += 1
        self.adj_lst[self.n -1] = []
        for row in self.adj_mat:
            row.append(0)
        self.adj_mat.append([0] * self.n)

    def add_edge(self, v, u):
        if v != u and 0 <= v < self.n and 0 <= u < self.n:
            if u not in self.adj_lst[v]:
                self.adj_lst[v].append(u)
                self.adj_mat[v][u] = 1

    def remove_edge(self, v, u):
        if v != u and 0 <= v < self.n and 0 <= u < self.n:
            if u in self.adj_lst[v]:
                self.adj_lst[v].remove(u)
            self.adj_mat[v][u] = 0

    def from_adj_lst(self, adjacency_lst):
        self.adj_lst = {k: list(v) for k, v in adjacency_lst.items()}
        self.n = len(adjacency_lst)

        self.adj_mat = [[0] * self.n for _ in range(self.n)]
        for v, neighbors in self.adj_lst.items():
            for u in neighbors:
                if 0 <= u < self.n:
                    self.adj_mat[v][u] = 1
        return self.adj_mat

    def from_adj_mat(self, adjacency_mat):
        self.adj_mat = [row[:] for row in adjacency_mat]
        self.n = len(adjacency_mat)
        self.adj_lst = {i: [] for i in range(self.n)}
        for v in range(self.n):
            for u in range(self.n):
                if self.adj_mat[v][u] == 1:
                    self.adj_lst[v].append(u)
        return self.adj_lst

    def show_adj_lst(self):
        for v in range(self.n):
            print(f'{v}: {self.adj_lst[v]}')

    def show_adj_mat(self):
        for row in self.adj_mat:
            print(row)

    def neighbors(self, v):
        if 0 <= v <= self.n:
            return self.adj_lst[v]
        else:
            print('Vertex not found')
            return []




g = Graph(4)
g.add_edge(3,2)
g.add_edge(1,0)
g.add_edge(1,2)
g.add_edge(0,2)
g.add_edge(3,0)
g.show_adj_mat()
g.show_adj_lst()
print(g.neighbors(0))