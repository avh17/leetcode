class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [
            (0,1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        dist = [[float("inf")]*COLS for _ in range(ROWS)]
        dist[0][0] = 0

        q = deque([(0, 0, 0)]) # row, col, cost

        while q:
            r, c, cost = q.popleft()

            if cost>dist[r][c]:
                continue

            if (r,c) == (ROWS-1, COLS-1):
                return cost

            for i, (dr, dc) in enumerate(directions, 1):
                nr, nc = r+dr, c+dc

                if 0<=nr<ROWS and 0<=nc<COLS:
                    weight = 0 if grid[r][c] == i else 1
                    new_cost = cost+weight


                    if new_cost < dist[nr][nc]:
                        dist[nr][nc] = new_cost # relaxation

                        if weight == 0:
                            q.appendleft((nr, nc, new_cost))
                        else:
                            q.append((nr, nc, new_cost)) # process costlier path later


        return -1