class UnionFind:

	def __init__(self, n: int):
		self.parent = list(range(n))
		self.rank = [1] * n

	def find(self, p: int, halving: bool=True) -> int:
		if p != self.parent[p]:
			self.parent[p] = self.find(self.parent[p]) 
		return self.parent[p]

	def union(self, p: int, q: int) -> bool:
		prt, qrt = self.find(p), self.find(q)
		if prt == qrt: return False 
		if self.rank[prt] > self.rank[qrt]: prt, qrt = qrt, prt 
		self.parent[prt] = qrt
		self.rank[qrt] += self.rank[prt]
		return True


class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        ans = []
        uf = UnionFind(n)
        for u, v in requests: 
            uu = uf.find(u)
            vv = uf.find(v)
            for x, y in restrictions: 
                xx = uf.find(x)
                yy = uf.find(y)
                if uu == xx and vv == yy or uu == yy and vv == xx: 
                    ans.append(False)
                    break 
            else: 
                ans.append(True)
                uf.union(u, v)
        return ans 