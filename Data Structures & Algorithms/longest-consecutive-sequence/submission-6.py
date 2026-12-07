class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        starts = set()

        for n in numsSet:
            if n-1 not in numsSet:
                starts.add(n)
        res = 0
        
        for n in starts:
            cnt = 0
            curr = n

            while curr in numsSet:
                cnt+=1
                curr+=1
            res = max(cnt, res)

        return res 
