class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_map = {}
        for num in nums:
            freq_map[num] = 1+freq_map.get(num,0)

        heap = []
        for num in freq_map:
            heapq.heappush(heap, (freq_map[num], num))

            if len(heap) > k:
                heapq.heappop(heap)
                        
        res = []
        for count, num in heap:
            res.append(num)

        return res