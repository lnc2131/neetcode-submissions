class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for r, x in enumerate(numbers):
            need = target - x
            
            l = 0 
            while l < r: 
                if numbers[l] == need:
                    return [l+1, r+1]
                l += 1 