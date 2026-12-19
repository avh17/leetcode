class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq = {0 : 1}
        prefix_sum = 0
        res = 0

        for num in nums:
            prefix_sum+= num
            res += freq.get(prefix_sum-k, 0)
            freq[prefix_sum] = 1+freq.get(prefix_sum, 0)

        return res
            # 1, 1, 1 cur_prefix = 3
            # 1 prev_prefix = 1
            # cur_prefix - prev_prefix = k => prev_prefix = cur_prefix - k