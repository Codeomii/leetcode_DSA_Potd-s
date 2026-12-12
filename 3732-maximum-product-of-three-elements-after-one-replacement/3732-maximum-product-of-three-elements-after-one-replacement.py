
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        m = 10**5
        return max(
            m * nums[-1] * nums[-2],
            -m * nums[0] * nums[-1],
            m * nums[0] * nums[1],
            -m * nums[0] * nums[1]
        )
