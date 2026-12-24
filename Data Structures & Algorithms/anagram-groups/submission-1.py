class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) 
        #create a defaultdict where missing keys will default to an empty list 

        for s in strs:
            count = [0] * 26 
            for c in s: 
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        
        return list(res.values())


