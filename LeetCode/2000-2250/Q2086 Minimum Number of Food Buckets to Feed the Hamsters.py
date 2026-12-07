class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        placements = list(hamsters)
        n = len(placements)
        res = 0
        for i in range(n):
            if placements[i] == 'H':
                if i - 1 >= 0 and placements[i - 1] == 'X':
                    continue
                if i + 1 < n and placements[i + 1] == '.':
                    res += 1
                    placements[i + 1] = 'X'
                elif i - 1 >= 0 and placements[i - 1] == '.':
                    res += 1
                    placements[i - 1] = 'X'
                else:
                    return -1
        return res


s = Solution()
print(s.minimumBuckets(hamsters="H..H"))
print(s.minimumBuckets(hamsters=".H.H."))
print(s.minimumBuckets(hamsters=".HHH."))
print(s.minimumBuckets(hamsters=".HHH."))
print(s.minimumBuckets(hamsters="H"))
print(s.minimumBuckets(hamsters="."))
