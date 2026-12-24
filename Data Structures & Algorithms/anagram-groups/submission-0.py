class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def isAnagram(str1, str2): 
            if len(str1) != len(str2):
                return False 
        
            cntS = {} 
            cntT = {} 

            for i in range(len(str1)):
                cntS[str1[i]] = cntS.get(str1[i], 0) + 1
                cntT[str2[i]] = cntT.get(str2[i], 0) + 1 
            
            return cntS == cntT 
        
        found = False 
        
        output = [[strs[0]]]
        for i, word in enumerate(strs[1:]):
            found = False
            for j, lead in enumerate(output): 
                if isAnagram(word, lead[0]):
                    output[j].append(word)
                    found = True 
            if found == False:
                output.append([word])
        
        return output 
                
            



