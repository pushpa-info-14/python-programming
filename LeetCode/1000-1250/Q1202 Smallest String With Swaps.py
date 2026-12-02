from collections import defaultdict


class DisjointSet:
    def __init__(self):
        self._parent = {}

    def find(self, x):
        if x not in self._parent:
            self._parent[x] = x
        while x != self._parent[x]:
            self._parent[x] = self._parent[self._parent[x]]
            x = self._parent[x]
        return x

    def union(self, x, y):
        self._parent[self.find(x)] = self._parent[self.find(y)]

    def groups(self):
        groups = defaultdict(set)
        for x in self._parent:
            groups[self.find(x)].add(x)
        return groups.values()


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        ds = DisjointSet()
        for x, y in pairs:
            ds.union(x, y)
        res = list(s)
        for group in ds.groups():
            cur = []
            for index in group:
                cur.append(s[index])
            cur.sort()
            for i, index in enumerate(sorted(group)):
                res[index] = cur[i]
        return ''.join(res)


s = Solution()
# print(s.smallestStringWithSwaps(s="dcab", pairs=[[0, 3], [1, 2]]))
# print(s.smallestStringWithSwaps(s="dcab", pairs=[[0, 3], [1, 2], [0, 2]]))
# print(s.smallestStringWithSwaps(s="cba", pairs=[[0, 1], [1, 2]]))
print(s.smallestStringWithSwaps(s="xwwbesrhlaoucciymqe",
                                pairs=[[12, 5], [17, 8], [0, 8], [8, 13], [16, 10], [4, 15], [11, 12], [2, 11], [14, 7],
                                       [13, 18], [1, 10], [4, 8], [2, 17], [8, 1], [15, 13], [16, 12], [16, 18],
                                       [13, 11], [12, 0]]))
