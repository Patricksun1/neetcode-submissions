class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = height[l]
        maxR = height[r]
        total = 0

        while l <= r:
            if maxL < maxR:
                if height[l] > maxL:
                    maxL = height[l]
                
                total += maxL - height[l] 
                l += 1
            else:
                if height[r] > maxR:
                    maxR = height[r]
                
                total += maxR - height[r]
                r -= 1

        return total


        