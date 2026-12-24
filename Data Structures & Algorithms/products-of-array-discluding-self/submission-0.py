from collections import deque 

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix_product = [1] 
        for x in nums[:-1]:
            prefix_product.append(prefix_product[-1] * x)
        
        postfix_product = deque()
        postfix_product.append(1) 

        backward_nums = nums[::-1]
        for x in backward_nums[:-1]:
            postfix_product.appendleft(postfix_product[0]*x)
        
        out = [] 
        for i in range(len(prefix_product)):
            out.append(prefix_product[i] * postfix_product[i])

        return out 

        