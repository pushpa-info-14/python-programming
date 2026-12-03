import collections


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign unique group ids to items with no group (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Initialize graphs and degrees
        item_graph = collections.defaultdict(list)
        item_degree = [0] * n
        group_graph = collections.defaultdict(list)
        group_degree = [0] * group_id

        # 3. Build graphs and degrees
        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_degree[i] += 1
                if group[i] != group[prev]:
                    group_graph[group[prev]].append(group[i])
                    group_degree[group[i]] += 1

        # 4. Helper for Topo Sort
        def topo_sort(graph, degree):
            res = []
            queue = collections.deque([node for node in range(len(degree)) if degree[node] == 0])
            while queue:
                curr = queue.popleft()
                res.append(curr)
                for neighbor in graph[curr]:
                    degree[neighbor] -= 1
                    if degree[neighbor] == 0:
                        queue.append(neighbor)
            return res if len(res) == len(degree) else []

        # 5. Topo sort items and groups
        item_order = topo_sort(item_graph, item_degree)
        group_order = topo_sort(group_graph, group_degree)
        if not item_order or not group_order: return []

        # 6. Group items and build final answer
        ordered_groups = collections.defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)

        res = []
        for g in group_order:
            res.extend(ordered_groups[g])
        return res


s = Solution()
print(s.sortItems(n=8, m=2, group=[-1, -1, 1, 0, 0, 1, 0, -1], beforeItems=[[], [6], [5], [6], [3, 6], [], [], []]))
print(s.sortItems(n=8, m=2, group=[-1, -1, 1, 0, 0, 1, 0, -1], beforeItems=[[], [6], [5], [6], [3], [], [4], []]))
