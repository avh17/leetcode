class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # 1, 1, 1 k = 2
        freq = {0: 1}

        prefix = 0
        res = 0
        for num in nums:
            prefix+=num
            res += freq.get(prefix-k, 0)
            freq[prefix] = 1+freq.get(prefix, 0)

        return res