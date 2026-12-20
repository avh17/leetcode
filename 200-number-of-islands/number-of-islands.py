class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        directions = [(0,1), (1, 0), (-1, 0), (0, -1)]
        seen = set()
        num_islands = 0

        def dfs(r,c):
            
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if min(nr, nc)<0 or nr>=ROWS or nc>=COLS or (nr, nc) in seen or grid[nr][nc]=="0":
                    continue
                seen.add((nr, nc))
                dfs(nr, nc)
                

        for r in range(ROWS): # O(n)
            for c in range(COLS): # O(m)
                if grid[r][c]=="1" and (r, c) not in seen:
                    dfs(r,c)
                    num_islands+=1

        return num_islands