class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = {} 
        freq = [[] for _ in range(len(nums)+1)]
        output = []
        for i, x in enumerate(nums):
            cnt[x] = cnt.get(x, 0) + 1 
        
        for num, occur in cnt.items():
            freq[occur].append(num)

        counter = 0 
        for i in range(len(freq))[::-1]:
            if len(freq[i]) != 0:
                for j in range(len(freq[i])):
                    if counter < k:
                        output.append(freq[i][j])
                        counter += 1 

        return output
                



