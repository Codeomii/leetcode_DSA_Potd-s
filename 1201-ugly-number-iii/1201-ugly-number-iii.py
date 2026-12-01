
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        from math import gcd

        def lcm(x, y):
            return x * y // gcd(x, y)

        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        def count(x):
            return x//a + x//b + x//c - x//ab - x//bc - x//ac + x//abc

        l, r = 1, 2 * 10**9

        while l < r:
            mid = (l + r) // 2

            if count(mid) >= n:
                r = mid
            else:
                l = mid + 1

        return l
