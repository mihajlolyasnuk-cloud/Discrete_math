import random
import time

def random_orgraph_adj_lst(n, density):
    g = {i: [] for i in range(n)}
    for v in range(n):
        for u in range(n):
            if v != u and random.randint(0,100) < density:
                g[v].append(u)
    return g

def random_orgroph_adj_mat(n, density):
    mat = [[0]*n for _ in range(n)]
    for v in range(n):
        for u in range(n):
            if v != u and random.randint(0,100) < density:
                mat[v][u] = 1
    return mat

def kasaraio_lst(lst):
    n = len(lst)
    visited = [False for _ in range(n)]
    g = lst
    gi = {i: [] for i in range(n)}
    tout = []

    for v in range(n):
        for u in g[v]:
            gi[u].append(v)

    def dfs_1(v):
        visited[v] = True
        for u in g[v]:
            if not visited[u]:
                dfs_1(u)
        tout.append(v)

    for i in range(n):
        if not visited[i]:
            dfs_1(i)

    def dfs_2(v):
        visited[v] = True
        for u in gi[v]:
            if not visited[u]:
                dfs_2(u)

    visited = [False for i in range(n)]
    k = 0

    for v in reversed(tout):
        if not visited[v]:
            dfs_2(v)
            k+=1
    return k


def kasaraio_mat(mat):
    n = len(mat)
    visited = [False for _ in range(n)]
    tout = []

    def dfs1(v):
        visited[v] = True
        for u in range(n):
            if mat[v][u] == 1 and not visited[u]:
                dfs1(u)
        tout.append(v)

    for i in range(n):
        if not visited[i]:
            dfs1(i)

    tr = [[0] * n for _ in range(n)]
    for v in range(n):
        for u in range(n):
            tr[u][v] = mat[v][u]

    visited = [False for _ in range(n)]
    k = 0

    def dfs2(v):
        visited[v] = True
        for u in range(n):
            if tr[v][u] == 1 and not visited[u]:
                dfs2(u)

    for v in reversed(tout):
        if not visited[v]:
            dfs2(v)
            k += 1
    return k



n = int(input('vertexes>>>'))
d = int(input('density>>>'))
iterations = int(input('iterations>>>'))

graphs = [random_orgraph_adj_lst(n, d) for _ in range(iterations)]
matrixes = [random_orgroph_adj_mat(n, d) for _ in range(iterations)]

start = time.perf_counter()
counter_lst = [kasaraio_lst(g) for g in graphs]
finish = time.perf_counter() - start
print(finish/len(graphs))

start = time.perf_counter()
counter_mat = [kasaraio_mat(m) for m in matrixes]
finish = time.perf_counter() - start
print(finish/len(matrixes))





