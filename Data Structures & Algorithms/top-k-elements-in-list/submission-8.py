class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums) + 1)]
        freq = defaultdict(int)
        res = []
        for num in nums:
            freq[num] += 1
        
        for num, reps in freq.items():
            bucket[reps].append(num)


        for i in range(len(bucket) - 1, -1, -1):
            for e in bucket[i]:
                res.append(e)
            if len(res) == k:
                return res
        
        return res