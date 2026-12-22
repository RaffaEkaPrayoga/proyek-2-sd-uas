from .hash_table import HashTable
from .struktur_data import Queue, Stack


class Graph:
    def __init__(self):
        self.names = []                 # indeks -> nama gedung
        self.index = HashTable()        # nama gedung -> indeks
        self.adj = []

    def add_vertex(self, name):
        self.index.insert(name, len(self.names))
        self.names.append(name)
        self.adj.append([])

    def add_edge(self, a, b, jarak):
        i, j = self.index.search(a), self.index.search(b)
        self.adj[i].append((j, jarak))
        self.adj[j].append((i, jarak))

    def bfs(self, start, goal):
        """Rute dengan transit paling sedikit. Hasil: (rute, urutan_kunjungan)."""
        s, g = self.index.search(start), self.index.search(goal)
        parent = [None] * len(self.names)
        visited = [False] * len(self.names)
        visited[s] = True
        q, urutan = Queue(), []
        q.enqueue(s)
        while q.size:
            u = q.dequeue()
            urutan.append(self.names[u])
            if u == g:
                rute = []
                while u is not None:
                    rute.append(self.names[u])
                    u = parent[u]
                return rute[::-1], urutan
            for v, _ in self.adj[u]:
                if not visited[v]:
                    visited[v], parent[v] = True, u
                    q.enqueue(v)
        return None, urutan

    def dfs(self, start):
        """Urutan kunjungan semua gedung yang terjangkau."""
        visited = [False] * len(self.names)
        st, urutan = Stack(), []
        st.push(self.index.search(start))
        while not st.is_empty():
            u = st.pop()
            if visited[u]:
                continue
            visited[u] = True
            urutan.append(self.names[u])
            for v, _ in reversed(self.adj[u]):   # tetangga pertama diproses dulu
                if not visited[v]:
                    st.push(v)
        return urutan

    def rute_dfs(self, start, goal):
        """Jalur pertama yang ditemukan DFS menuju tujuan (belum tentu terpendek)."""
        g = self.index.search(goal)
        parent = [None] * len(self.names)
        visited = [False] * len(self.names)
        st = Stack()
        st.push((self.index.search(start), None))
        while not st.is_empty():
            u, asal = st.pop()
            if visited[u]:
                continue
            visited[u], parent[u] = True, asal
            if u == g:
                rute = []
                while u is not None:
                    rute.append(self.names[u])
                    u = parent[u]
                return rute[::-1]
            for v, _ in reversed(self.adj[u]):
                if not visited[v]:
                    st.push((v, u))
        return None

    def jarak(self, rute):
        total = 0
        for a, b in zip(rute, rute[1:]):
            j = self.index.search(b)
            total += next(d for v, d in self.adj[self.index.search(a)] if v == j)
        return total
