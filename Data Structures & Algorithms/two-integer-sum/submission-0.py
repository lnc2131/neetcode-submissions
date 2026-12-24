class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashtable = {} 

        for i, x in enumerate(nums):
            need = target - nums[i] 
            if need in hashtable:
                return [hashtable[need],i ]
            else:
                hashtable[x] = i 
