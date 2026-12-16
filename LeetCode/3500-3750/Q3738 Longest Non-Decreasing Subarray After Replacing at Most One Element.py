class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                prefix[i] = prefix[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suffix[i] = suffix[i + 1] + 1
        res = max(max(prefix), max(suffix))
        if res != n:
            res += 1
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                res = max(res, prefix[i - 1] + 1 + suffix[i + 1])
            else:
                res = max(res, prefix[i - 1] + 1, 1 + suffix[i + 1])
        return res


s = Solution()
print(s.longestSubarray(nums=[1, 2, 3, 1, 2]))
print(s.longestSubarray(nums=[2, 2, 2, 2, 2]))
print(s.longestSubarray(nums=[8, -8]))
