
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        cnt = {} 
        res = 0 
        for r in range(len(s)):
            cnt[s[r]] = cnt.get(s[r], 0) + 1 
            
            while cnt[s[r]] > 1:
                cnt[s[l]] -= 1
                l += 1
            
            res = max(r - l + 1, res)
            
        
        return res
            
        
