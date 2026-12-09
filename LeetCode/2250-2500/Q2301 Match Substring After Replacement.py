from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = defaultdict(list)
        unique_subs = set()
        for i in range(len(s) - len(sub) + 1):
            unique_subs.add(s[i: i + len(sub)])
        for old, new in mappings:
            mp[old].append(new)

        for u in unique_subs:
            if u == sub:
                return True
            flag = True
            for i in range(len(sub)):
                if u[i] == sub[i] or u[i] in mp[sub[i]]:
                    continue
                else:
                    flag = False
                    break
            if flag:
                return True
        return False


s = Solution()
print(s.matchReplacement(s="fool3e7bar", sub="leet", mappings=[["e", "3"], ["t", "7"], ["t", "8"]]))
print(s.matchReplacement(s="fooleetbar", sub="f00l", mappings=[["o", "0"]]))
print(s.matchReplacement(s="Fool33tbaR", sub="leetd",
                         mappings=[["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]]))
