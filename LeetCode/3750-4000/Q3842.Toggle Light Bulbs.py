from collections import Counter


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = []
        counter = Counter(bulbs)
        for b in counter.keys():
            if counter[b] % 2:
                res.append(b)
        return sorted(res)


s = Solution()
print(s.toggleLightBulbs(bulbs=[10, 30, 20, 10]))
print(s.toggleLightBulbs(bulbs=[100, 100]))
