class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        res[0] = 1
        for i in range(1, len(nums)):
            res[i] = nums[i - 1] * res[i - 1] 
        
        suffix = 1
        for j in range(len(nums) - 1, -1, -1):
            res[j] = res[j] * suffix
            suffix *= nums[j]
    
        
        return res
