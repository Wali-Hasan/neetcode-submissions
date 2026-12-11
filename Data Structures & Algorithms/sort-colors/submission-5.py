class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        freq = [0] * 3


        for n in nums:
            freq[n]+=1
        i=0
        for v in range(len(freq)):
            for f in range(freq[v]):
                nums[i] =v
                i+=1
