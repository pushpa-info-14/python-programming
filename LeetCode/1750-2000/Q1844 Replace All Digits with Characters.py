class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        res = list(s)
        for i in range(1, n, 2):
            res[i] = chr(ord(s[i - 1]) + int(s[i]))
        return ''.join(res)


s = Solution()
print(s.replaceDigits(s="a1c1e1"))
print(s.replaceDigits(s="a1b2c3d4e"))
