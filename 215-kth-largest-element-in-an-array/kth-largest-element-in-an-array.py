class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []

        for num in nums:
            heapq.heappush(heap, -num)

        while k:
            res = -heapq.heappop(heap)
            k-=1
        
        return res

        