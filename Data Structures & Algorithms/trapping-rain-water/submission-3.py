class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = height[l]
        maxR = height[r]
        total = 0

        while l < r:
            if height[l] > maxL:
                maxL = height[l]
            
            if height[r] > maxR:
                maxR = height[r]

            
            if maxR > maxL:
                total += (maxL - height[l])
                l += 1
            else:
                total += (maxR - height[r])
                r -= 1

        return total 
        