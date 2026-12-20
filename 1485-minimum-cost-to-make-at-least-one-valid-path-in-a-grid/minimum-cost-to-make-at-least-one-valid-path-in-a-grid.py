class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        directions = {1:(0,1), 2:(0, -1), 3:(1,0), 4:(-1, 0)}

        dist = [[float("inf")]*n for _ in range(m)]
        dist[0][0] = 0

        q = deque([(0, 0, 0)])

        while q:
            r, c, cost = q.popleft()

            if cost > dist[r][c]:
                continue

            if (r,c) == (m-1, n-1):
                return cost

            for d in directions:
                dr, dc = directions[d]
                nr, nc = r+dr, c+dc

                if (0<=nr<m) and (0<=nc<n):
                    weight = 0 if grid[r][c]==d else 1
                    new_cost = cost+weight

                    if new_cost < dist[nr][nc]:
                        dist[nr][nc] = new_cost

                        if weight == 0:
                            q.appendleft((nr, nc, new_cost))
                        else:
                            q.append((nr, nc, new_cost))

        return -1

                    