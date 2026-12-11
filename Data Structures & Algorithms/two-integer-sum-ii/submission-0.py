class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        remainder = defaultdict(int)
        for i, num in enumerate(numbers):
            if num in remainder:
                return [remainder[num] + 1, i + 1]
            rem = target - num
            remainder[rem] = i
        
        return []