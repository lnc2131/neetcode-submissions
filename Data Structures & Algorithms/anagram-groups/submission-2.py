class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #if we map all alphabet into an integer, wiht an array of size 26, all anagrams will have the same array technically 
        #we loop through "output list" List<Dictionary> , key is the word itself, if our current Ord list is the same as any of the items, first instance, value, we add it to that list, if not, append it as its own list of list in the end

        actual_dict = defaultdict(list)
        for word in strs: 
            curr_dict = [0] * 26
            for char in word: 
                alm = ord(char) - ord("a")
                curr_dict[alm] += 1 
            actual_dict[tuple(curr_dict)].append(word)
        return [n for n in actual_dict.values()]

