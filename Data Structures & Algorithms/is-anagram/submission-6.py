class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        if len(s) != len(t):
            return False 
        for c in s:
            if seen.get(c) == None:
                seen[c] = 1
            else:
                seen[c] += 1
        
        for c in t:
            if seen.get(c) == None or seen.get(c) <= 0:
                return False
            else:
                seen[c] -= 1
        
        return True
        
