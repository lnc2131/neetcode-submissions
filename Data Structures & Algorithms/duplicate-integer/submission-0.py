class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cnt = set() 

        for val in nums:
            if val in cnt: 
                return True
            else:
                cnt.add(val) 
        
        return False
