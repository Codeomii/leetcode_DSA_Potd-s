class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        par = list(range(n))

        def find(x):
            if par[x] != x:
                par[x] = find(par[x])
            return par[x]

        for a, b in pairs:
            x, y = find(a), find(b)
            if x != y:
                par[x] = y

        from collections import defaultdict
        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        ans = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, c in zip(sorted(indices), chars):
                ans[i] = c

        return ''.join(ans)
