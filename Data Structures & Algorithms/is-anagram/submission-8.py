class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = defaultdict(int)
        if len(s) != len(t):
            return False
            
        for c in s:
            seen[c] += 1
        
        for c in t:
            if seen.get(c) is None:
                return False
            
            if seen.get(c) == 0:
                return False

            seen[c] -= 1

        return True
        
