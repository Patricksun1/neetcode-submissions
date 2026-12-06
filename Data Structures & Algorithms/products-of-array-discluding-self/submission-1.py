class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        rightprods = [0] * len(nums)
        leftprods = [0] * len(nums)
        leftprods[0] = 1
        rightprods[len(nums) - 1] = 1
        res = []

        for i in range(0, len(nums) - 1):
            leftprods[i + 1] = nums[i] * leftprods[i]
        
        for i in range(len(nums) - 1, 0, -1):
            rightprods[i - 1] = nums[i] * rightprods[i]


        for i in range(len(nums)):

            res.append(leftprods[i] * rightprods[i])
        
        return res
        
