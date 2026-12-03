from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        g1 = [[] for _ in range(n)]
        g2 = [[] for _ in range(m)]
        d1 = [0] * n
        d2 = [0] * m

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    g1[j].append(i)
                    d1[i] += 1
                else:
                    g2[group[j]].append(group[i])
                    d2[group[i]] += 1

        def topo(g, d):
            q = deque(i for i in range(len(d)) if d[i] == 0)
            res = []

            while q:
                u = q.popleft()
                res.append(u)

                for v in g[u]:
                    d[v] -= 1
                    if d[v] == 0:
                        q.append(v)

            return res if len(res) == len(d) else []

        items = topo(g1, d1)
        groups = topo(g2, d2)

        if not items or not groups:
            return []

        ans = [[] for _ in range(m)]

        for i in items:
            ans[group[i]].append(i)

        return [i for g in groups for i in ans[g]]