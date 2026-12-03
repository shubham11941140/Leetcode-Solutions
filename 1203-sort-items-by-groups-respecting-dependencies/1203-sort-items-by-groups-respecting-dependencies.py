class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        g = group[:]
        for i in range(n):
            if g[i] < 0:
                g[i] = m
                m += 1

        adj = [[] for _ in range(n)]
        indeg = [0] * n
        gadj = [[] for _ in range(m)]
        gin = [0] * m

        for i, bs in enumerate(beforeItems):
            gi = g[i]
            indeg[i] = len(bs)
            for j in bs:
                adj[j].append(i)
                gj = g[j]
                if gj != gi:
                    gadj[gj].append(gi)
                    gin[gi] += 1

        q = [i for i in range(n) if indeg[i] == 0]
        for x in q:
            for y in adj[x]:
                indeg[y] -= 1
                if indeg[y] == 0:
                    q.append(y)
        if len(q) < n:
            return []

        gq = [i for i in range(m) if gin[i] == 0]
        for x in gq:
            for y in gadj[x]:
                gin[y] -= 1
                if gin[y] == 0:
                    gq.append(y)
        if len(gq) < m:
            return []

        members = [[] for _ in range(m)]
        for x in q:
            members[g[x]].append(x)
        return [x for gr in gq for x in members[gr]]