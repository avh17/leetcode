class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        memo = {}

        m = len(matrix)
        n = len(matrix[0])

        directions = [(0,1), (1, 0), (0,-1), (-1,0)]

        def dfs(r, c):
            if (r,c) in memo:
                return memo[(r,c)]

            memo[(r,c)]=1

            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (0<=nr<m) and (0<=nc<n) and matrix[nr][nc]>matrix[r][c]:
                    memo[(r, c)] = max(memo[(r,c)], 1+dfs(nr, nc))

            return memo[(r,c)]
            

        res = 1
        for i in range(m):
            for j in range(n):
                res = max(res, dfs(i, j))

        return res

