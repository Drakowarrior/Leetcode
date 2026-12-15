class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    max_r, max_c = i, j
                    stack = [(i, j)]
                    land[i][j] = 2
                    while stack:
                        r, c = stack.pop()
                        max_r = max(max_r, r)
                        max_c = max(max_c, c)
                        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                            if 0 <= nr < m and 0 <= nc < n and land[nr][nc] == 1:
                                land[nr][nc] = 2
                                stack.append((nr, nc))
                    ans.append([i, j, max_r, max_c])

        return ans