class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        s = 0
        mini = float('inf')
        ans = 0
        n = len(nums)

        for i in range(n):
            s += nums[i]
            left = s // (i + 1)
            right = (total - s) // (n - i - 1) if i != n - 1 else 0
            diff = abs(left - right)

            if diff < mini:
                mini = diff
                ans = i

        return ans