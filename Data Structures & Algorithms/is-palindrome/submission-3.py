class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        pattern = r"[a-zA-Z0-9]"
        new = ""
        for c in s:
            if re.fullmatch(pattern, c):
                new += c
        
        l = 0
        r = len(new) - 1

        while l <= r:            
            if new[l].lower() != new[r].lower():
                return False
            l += 1
            r -= 1
            
        return True