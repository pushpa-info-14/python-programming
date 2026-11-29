class DisjointSet:
    def __init__(self, n):
        self.size = [1] * (n + 1)
        self.parent = list(range(n + 1))

    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        if x != y:
            if self.size[x] < self.size[y]:
                self.parent[x] = y
                self.size[y] += self.size[x]
            else:
                self.parent[y] = x
                self.size[x] += self.size[y]


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        ds = DisjointSet(n)
        res = []
        for u, v in requests:
            if ds.find(u) == ds.find(v):
                res.append(True)
            else:
                is_valid = True
                for x, y in restrictions:
                    check1 = ds.find(x) == ds.find(u) and ds.find(y) == ds.find(v)
                    check2 = ds.find(y) == ds.find(u) and ds.find(x) == ds.find(v)
                    if check1 or check2:
                        is_valid = False
                        break
                if is_valid:
                    ds.union(u, v)
                res.append(is_valid)
        return res


s = Solution()
print(s.friendRequests(n=3, restrictions=[[0, 1]], requests=[[0, 2], [2, 1]]))
print(s.friendRequests(n=3, restrictions=[[0, 1]], requests=[[1, 2], [0, 2]]))
print(s.friendRequests(n=5, restrictions=[[0, 1], [1, 2], [2, 3]], requests=[[0, 4], [1, 2], [3, 1], [3, 4]]))
