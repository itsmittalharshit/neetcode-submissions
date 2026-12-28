import queue
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l = dict()

        for i in nums:
            l[i] = l.get(i, 0) + 1
        
        x = queue.PriorityQueue()
        for i in l:
            x.put((-l[i],i))
        
        e = []
        for i in range(k):
            priority, task = x.get()
            e.append(task)

        return e


        