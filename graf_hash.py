class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        self.adj ={}
        self.num_arestes= 0

        if ln is not None:
            for vertex in ln:
                self.insert_vertex(vertex)

        if lv is not None:
            if lp is not None:
                for (origen, desti), pes in zip(lv, lp):
                    self.insert_edge(origen, desti, pes)
            else:
                for origen, desti in lv:
                    self.insert_edge(origen, desti, 1)

    def insert_vertex(self, x) -> None:
        if x not in self.adj:
            self.adj[x]= {}

    def insert_edge(self, n1, n2, p=1) -> None:
        if n1 not in self.adj or n2 not in self.adj:
            return
        if n2 not in self.adj[n1]:
            self.num_arestes+= 1
        self.adj[n1][n2]= p
        self.adj[n2][n1]= p

    def remove_edge(self, n1, n2) -> None:
        if n1 in self.adj and n2 in self.adj[n1]:
            del self.adj[n1][n2]
            del self.adj[n2][n1]
            self.num_arestes-= 1

    def remove_vertex(self, x) -> None:
        if x not in self.adj:
            return
        for vei in self.adj[x]:
            del self.adj[vei][x]
            self.num_arestes-= 1
        del self.adj[x]

    def has_edge(self, n1, n2) -> bool:
        return n1 in self.adj and n2 in self.adj[n1]

    def weight(self, n1, n2):
        if n1 in self.adj and n2 in self.adj[n1]:
            return self.adj[n1][n2]
        return None

    def degree(self, x) -> int:
        return len(self.adj[x])

    def num_vertices(self) -> int:
        return len(self.adj)

    def num_edges(self) -> int:
        return self.num_arestes

    def vertices(self):
        return iter(self.adj)

    def edges(self, x):
        return iter(self.adj[x])