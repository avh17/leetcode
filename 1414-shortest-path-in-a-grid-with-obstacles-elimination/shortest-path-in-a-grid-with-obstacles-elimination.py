class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        q = deque([(0, (0, 0, k))])
        visited = set([(0, 0, k)])

        if k >= (ROWS-1)+(COLS-1):
            return ROWS+COLS-2

        directions = [(0,1), (1, 0), (0,-1), (-1,0)]

        while q:
            steps_taken, (row, col, removals_left) = q.popleft()

            if (row, col) == (ROWS-1, COLS-1):
                return steps_taken

            for dr, dc in directions:
                new_row, new_col = row+dr, col+dc

                if 0<=new_row<ROWS and 0<=new_col<COLS:
                    new_removals = removals_left - grid[new_row][new_col]
                    new_state = (steps_taken, (new_row, new_col, new_removals))
                    if new_removals>=0 and (new_row, new_col, new_removals) not in visited:
                        visited.add((new_row, new_col, new_removals))
                        q.append((steps_taken+1, (new_row, new_col, new_removals)))
        
        return -1
        