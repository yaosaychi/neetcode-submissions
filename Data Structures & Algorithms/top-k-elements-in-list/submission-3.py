class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap = Counter(nums)

        

        tups = []

        for num,val in freqmap.items():
            tups.append((-val,num))

        heapq.heapify(tups)

        res = [heapq.heappop(tups)[1] for i in range(k)]

        return res