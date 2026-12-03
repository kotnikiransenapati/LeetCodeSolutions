class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        G = m
        for i in range(n):
            if group[i] == -1:
                group[i] = G
                G += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(G)]
        item_in = [0] * n
        group_in = [0] * G

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_in[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_in[group[i]] += 1

        def topo(graph, indeg, size):
            order = [i for i in range(size) if indeg[i] == 0]
            head = 0
            while head < len(order):
                u = order[head]
                head += 1
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        order.append(v)
            return order if len(order) == size else []

        item_order = topo(item_graph, item_in, n)
        group_order = topo(group_graph, group_in, G)
        if not item_order or not group_order:
            return []

        bucket = [[] for _ in range(G)]
        for item in item_order:
            bucket[group[item]].append(item)

        res = []
        for g in group_order:
            res.extend(bucket[g])
        return res
