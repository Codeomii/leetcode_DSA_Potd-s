class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        cov = [-1] * n
        for i, v in enumerate(lights):
            if v:
                l = max(0, i - v)
                cov[l] = max(cov[l], min(n - 1, i + v))
        pref = [cov[0]] * n
        for i in range(1, n):
            pref[i] = max(pref[i - 1], cov[i])
        ans = cur = 0
        while cur < n:
            if pref[cur] >= cur:
                cur = pref[cur] + 1
            else:
                ans += 1
                r = min(n - 1, cur + 2)
                cur = max(r, pref[r]) + 1
        return ans