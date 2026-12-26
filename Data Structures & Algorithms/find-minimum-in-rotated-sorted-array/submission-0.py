class Solution:
    def findMin(self, nums: List[int]) -> int:
        #using a variation of binary search algorithm we compare nums[mid] w nums[r] to find the smallest starting point in the "sorted array". if nums[mid] is smaller than nums[r], that means eveyrthing in the right half is in the "same order", and any possible "flips" would have occured in the left half. if nums[mid] is bigger than the nums[r] that means that there was a flip in the right half, and we run the same algo again. Our stopping point is when r = l 
        #the second part of the binary search is 

        l = 0 
        r = len(nums) - 1 

        while l < r: 
            mid = (l+r)//2 
            if nums[mid] < nums[r]: 
                r = mid
            else: 
                l = mid + 1 

        return nums[l]

        
        