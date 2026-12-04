class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0]==1 or grid[-1][-1]==1:
            return -1

        m = len(grid)
        n = len(grid[0])

        q = deque([(0, 0, 1)])
        directions = [(0,1),(1,0),(0, -1),(-1, 0),(1,1),(1,-1),(-1,1),(-1,-1)]

        grid[0][0] = 1

        while q:
            row, col, path_len = q.popleft()

            if (row, col) == (m-1, n-1):
                return path_len

            for dr, dc in directions:
                new_row, new_col = row+dr, col+dc
                if 0<=new_row<m and 0<=new_col<n and grid[new_row][new_col]==0:
                    grid[new_row][new_col] = 1
                    q.append((new_row, new_col, path_len+1))

        return -1
