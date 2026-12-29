class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        for i, t in enumerate(tasks):
            t.append(i)

        
        tasks.sort(key = lambda x: x[0])
        minHeap = []

        time = tasks[0][0]

        i = 0
        res = []
        while i < len(tasks) or minHeap:
            while i < len(tasks) and tasks[i][0] <= time:
                heapq.heappush(minHeap, (tasks[i][1], tasks[i][2]))
                i+=1
            if not minHeap:
                time = tasks[i][0]
            else:
                curr = heapq.heappop(minHeap)
                res.append(curr[1])
                time+=curr[0]
        return res
