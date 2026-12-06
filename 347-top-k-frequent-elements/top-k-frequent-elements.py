class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_map = {}
        for num in nums:
            freq_map[num] = 1+freq_map.get(num,0)

        n = len(nums)

        buckets = [[] for i in range(n+1)]

        for num, count in freq_map.items():
            buckets[count].append(num)

        res = []
        for i in range(n, 0, -1):
            res.extend(buckets[i])
            if len(res)==k:
                return res