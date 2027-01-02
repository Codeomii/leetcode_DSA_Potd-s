class Solution:
    def secondHighest(self, s: str) -> int:
        a = sorted(set(c for c in s if c.isdigit()), reverse=True)
        return int(a[1]) if len(a) > 1 else -1