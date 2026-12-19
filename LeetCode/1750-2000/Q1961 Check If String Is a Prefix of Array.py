class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        t = ''
        for word in words:
            t += word
            if len(t) > n:
                return False
            if len(t) == n:
                break
        if len(t) < n:
            return False
        for i in range(n):
            if s[i] != t[i]:
                return False
        return True


s = Solution()
print(s.isPrefixString(s="iloveleetcode", words=["i", "love", "leetcode", "apples"]))
print(s.isPrefixString(s="iloveleetcode", words=["apples", "i", "love", "leetcode"]))
print(s.isPrefixString(s="a", words=["aa","aaaa","banana"]))
