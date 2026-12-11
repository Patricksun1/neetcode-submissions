class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        heap = []
        for num, reps in freq.items():
            heap.append((reps, num))
        
        heapq.heapify(heap)

        res = []
        while len(heap) > k:
            heapq.heappop(heap)
        
        for reps, num in heap:
            res.append(num)
        
        return res
        