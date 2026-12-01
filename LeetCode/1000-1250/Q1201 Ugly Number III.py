from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(a, lcm(b, c))
        low, high = 1, 2 * 10 ** 9 + 1
        while low <= high:
            mid = (low + high) // 2
            cur = mid // a + mid // b + mid // c - mid // ab - mid // ac - mid // bc + mid // abc
            if cur < n:
                low = mid + 1
            else:
                high = mid - 1
        return low


s = Solution()
print(s.nthUglyNumber(n=3, a=2, b=3, c=5))
print(s.nthUglyNumber(n=4, a=2, b=3, c=4))
print(s.nthUglyNumber(n=5, a=2, b=11, c=13))
