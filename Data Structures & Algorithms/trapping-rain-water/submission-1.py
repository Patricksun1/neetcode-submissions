class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = height[l]
        maxR = height[r]
        total = 0

        while l < r:
            
            
            
            
            if maxR > maxL:
                l += 1
                if height[l] > maxL:
                    maxL = height[l]

                if maxL - height[l] >= 0:
                    total += maxL - height[l]
                 
            else:
                r -= 1
                if height[r] > maxR:
                    maxR = height[r]
                
                if maxR - height[r] >= 0:
                    total += maxR - height[r] 
                

        return total  
           


        