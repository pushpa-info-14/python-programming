class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for c in s:
            if len(st) == 0:
                st.append(c)
            else:
                cur = ord(c) % 26
                last = ord(st[-1])
                if cur == (last + 1) % 26 or cur == (last - 1) % 26:
                    st.pop()
                else:
                    st.append(c)
        return "".join(st)


s = Solution()
print(s.resultingString("abc"))
print(s.resultingString("adcb"))
print(s.resultingString("zadb"))
