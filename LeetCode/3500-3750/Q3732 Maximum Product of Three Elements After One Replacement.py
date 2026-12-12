from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = sorted([abs(x) for x in nums], reverse=True)
        return nums[0] * nums[1] * 10 ** 5


s = Solution()
print(s.maxProduct(nums=[-5, 7, 0]))
print(s.maxProduct(nums=[-4, -2, -1, -3]))
print(s.maxProduct(nums=[0, 10, 0]))
