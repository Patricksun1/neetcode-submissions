class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxArea = 0
        
        while l < r:
            x = r - l
            y = min(heights[l], heights[r])
            maxArea = max(maxArea, x * y)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return maxArea
            
