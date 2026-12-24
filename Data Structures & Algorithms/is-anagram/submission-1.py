class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cnt = {} 
        for char in s: 
            cnt[char] = cnt.get(char, 0) + 1
        
        for char in t: 
            if char not in cnt:
                return False 
            else:
                cnt[char] -= 1 
                if cnt[char] == 0: 
                    del cnt[char]
        
        for c in cnt:
            if cnt[c] != 0:
                return False 
        return True 