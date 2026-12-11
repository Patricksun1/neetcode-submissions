class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()

        maxlen = 0

        for num in nums:
            seen.add(num)

        for n in seen:
            length = 0
            if (n - 1) not in seen:
                num = n
                while num in seen:
                    length += 1
                    num += 1

            
            maxlen = max(length, maxlen)
        
        return maxlen

            