class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if freq.get(num) is None:
                freq[num] = 1
            else:
                freq[num] += 1
            
        
        heap = []
        for e in freq.items():
            heap.append((e[1], e[0]))
        
        heapq.heapify(heap)

        while len(heap) != k:
            heapq.heappop(heap)
        
        res = []
        for item in heap:
            res.append(item[1])
        return res