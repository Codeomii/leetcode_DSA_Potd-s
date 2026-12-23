class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = cur = 0

        for i, c in enumerate(s):
            x = ord(c) - ord('a')
            cur += i - last[x]
            ans += cur
            last[x] = i

        return ans
