def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    matriu =[[False]*(n+ 1) for _ in range(n +1)]
    graus =[0] *(n+ 1)

    for aresta in edges:
        u= aresta[0]
        v= aresta[1]
        if not matriu[u][v]:
            matriu[u][v]= True
            matriu[v][u]= True
            graus[u]+= 1
            graus[v]+= 1
    millor = None

    for i in range(1, n +1):
        for j in range(i+ 1, n +1):
            if matriu[i][j]:
                for k in range(j+ 1, n +1):
                    if matriu[i][k] and matriu[j][k]:
                        cost_trio =graus[i]+ graus[j]+ graus[k]- 6
                        if millor is None or cost_trio< millor:
                            millor =cost_trio
    if millor is None:
        return -1
    return millor