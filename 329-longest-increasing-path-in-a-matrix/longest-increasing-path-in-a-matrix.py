class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        memo = {}

        ROWS, COLS = len(matrix), len(matrix[0])
        directions = [(0,1), (1,0), (0,-1), (-1,0)]

        def dfs(r, c):
            if (r,c) in memo:
                return memo[(r,c)]

            memo[(r,c)] = 1
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (0<=nr<ROWS) and (0<=nc<COLS) and matrix[nr][nc]>matrix[r][c]:
                    memo[(r,c)] = max(memo[(r,c)], 1+dfs(nr, nc))

            return memo[(r,c)]

        res = 1

        for i in range(ROWS):
            for j in range(COLS):
                res = max(res, dfs(i, j))

        return res

        # time O(m*n)
        # space O(m*n)