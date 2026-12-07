class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = [[] for i in range(len(nums)+1)]

        counts = Counter(nums)

        for n, c in counts.items():
            freq[c].append(n)

        res = []
        for num_list in reversed(freq):
            if k<=0:
                break
            if not num_list:
                continue
            for n in num_list:
                res.append(n)
                k-=1
                if k <= 0:
                    break
        return res 