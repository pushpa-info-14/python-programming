from math import sqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))


s = Solution()
print(s.bulbSwitch(3))
print(s.bulbSwitch(0))
print(s.bulbSwitch(1))
