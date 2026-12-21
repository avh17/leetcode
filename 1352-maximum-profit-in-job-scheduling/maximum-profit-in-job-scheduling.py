class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        intervals = sorted(zip(startTime, endTime, profit))
        res = 0
        cache = {}
        def dfs(i):
            nonlocal res
            if i==len(intervals):
                return 0
            if i in cache:
                return cache[i]
            # dont include
            res = dfs(i+1)

            # include
            j = bisect.bisect(intervals, (intervals[i][1], -1, -1))
            cache[i] = res = max(res, dfs(j)+intervals[i][2])
            return res

        dfs(0)
        return res