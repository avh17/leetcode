class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        directions = [(0,1), (1, 0), (-1, 0), (0, -1)]
        seen = set()
        num_islands = 0

        def dfs(r,c):
            stack = [(r,c)] # O(n*m)
            seen.add((r,c)) # O(n*m)
            
            while stack: # O(n*m)
                row, col = stack.pop()
                for dr, dc in directions:
                    nr, nc = row+dr, col+dc
                    if min(nr, nc)<0 or nr>=ROWS or nc>=COLS or (nr, nc) in seen or grid[nr][nc]=="0":
                        continue
                    seen.add((nr, nc))
                    stack.append((nr, nc))
                

        for r in range(ROWS): # O(n)
            for c in range(COLS): # O(m)
                if grid[r][c]=="1" and (r, c) not in seen:
                    dfs(r,c)
                    num_islands+=1

        return num_islands