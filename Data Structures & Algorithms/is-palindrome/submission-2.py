class Solution:
    def isPalindrome(self, s: str) -> bool:

        s_lower = s.lower() 
        l = 0 
        r = len(s_lower) - 1
        
        while l < r: 
            while l < r and not self.alphaNum(s_lower[l]):
                l += 1
            while r > l and not self.alphaNum(s_lower[r]): 
                r -= 1
            if s_lower[l] != s_lower[r]: 
                return False
            l += 1 
            r -= 1
        
        return True

    def alphaNum(self, c):
        return ord('A') <= ord(c) <= ord('Z') or ord('a') <= ord(c) <= ord('z') or ord('0') <= ord(c) <= ord('9')
        