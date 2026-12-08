class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum = {0:1} 

        curr = res = 0 

        for n in nums: 
            curr+=n
            if curr - k in prefixSum:
                res+= prefixSum[curr-k]
            prefixSum[curr] = prefixSum.get(curr, 0) + 1

        return res 
        