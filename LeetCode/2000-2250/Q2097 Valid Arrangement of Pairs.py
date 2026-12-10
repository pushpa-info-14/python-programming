from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        degree_diff = defaultdict(int)  # out - in
        for u, v in pairs:
            adj[u].append(v)
            degree_diff[u] += 1
            degree_diff[v] -= 1
        start = pairs[0][0]
        for k in degree_diff:
            if degree_diff[k] == 1:
                start = k
                break
        res = []

        def dfs(node):
            while adj[node]:
                nei = adj[node].pop()
                dfs(nei)
                res.append([node, nei])

        dfs(start)
        return res[::-1]


s = Solution()
print(s.validArrangement(pairs=[[5, 1], [4, 5], [11, 9], [9, 4]]))
print(s.validArrangement(pairs=[[1, 3], [3, 2], [2, 1]]))
print(s.validArrangement(pairs=[[1, 2], [1, 3], [2, 1]]))
