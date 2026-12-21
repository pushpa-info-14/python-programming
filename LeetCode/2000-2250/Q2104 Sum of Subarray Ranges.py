class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        res = 0
        for i in range(n):
            mn = mx = nums[i]
            for j in range(i + 1, n):
                mn, mx = min(mn, nums[j]), max(mx, nums[j])
                res += mx - mn
        return res


s = Solution()
print(s.subArrayRanges(nums=[1, 2, 3]))
print(s.subArrayRanges(nums=[1, 3, 3]))
print(s.subArrayRanges(nums=[4, -2, -3, 4, 1]))
