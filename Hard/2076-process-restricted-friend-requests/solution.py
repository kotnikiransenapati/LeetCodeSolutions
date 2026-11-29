class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def find(self, i: int) -> int:
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def unite(self, i: int, j: int) -> None:
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j


class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        uf = UnionFind(n)
        result: List[bool] = []

        for u, v in requests:
            root_u = uf.find(u)
            root_v = uf.find(v)

            if root_u == root_v:
                result.append(True)
                continue

            can_connect = True
            for x, y in restrictions:
                root_x = uf.find(x)
                root_y = uf.find(y)
                if (root_u == root_x and root_v == root_y) or (root_u == root_y and root_v == root_x):
                    can_connect = False
                    break

            if can_connect:
                uf.unite(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result
