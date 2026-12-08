class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        first = 0
        mn = total
        mn_index = 0
        for i in range(n):
            first += nums[i]
            last = total - first
            if i != n - 1:
                cur = abs(first // (i + 1) - last // (n - i - 1))
            else:
                cur = first // (i + 1)
            if cur < mn:
                mn = cur
                mn_index = i
        return mn_index


s = Solution()
print(s.minimumAverageDifference(nums=[2, 5, 3, 9, 5, 3]))
print(s.minimumAverageDifference(nums=[0]))
