class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() 
        for num in nums: 
            if num not in seen: 
                seen.add(num) 
            else:
                return True
        return False 

        #O(N) Time Complexity 
        #O(N) Space Complexity 
