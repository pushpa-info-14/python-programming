from collections import defaultdict


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_to_index = defaultdict(int)
        for i, num in enumerate(nums):
            num_to_index[num] = i
        for x, y in operations:
            i = num_to_index[x]
            nums[i] = y
            num_to_index[y] = i
            del num_to_index[x]
        return nums


s = Solution()
print(s.arrayChange(nums=[1, 2, 4, 6], operations=[[1, 3], [4, 7], [6, 1]]))
print(s.arrayChange(nums=[1, 2], operations=[[1, 3], [2, 1], [3, 2]]))
