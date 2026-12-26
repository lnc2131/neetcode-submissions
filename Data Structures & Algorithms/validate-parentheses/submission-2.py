class Solution:
    def isValid(self, s: str) -> bool:

        #we use a list as a stack pop one in there if it is the leftie ones, as soon as we see a rightie one, we pop if it matches the prev one in the stack if it does bueno we keep going, if it doesnt it means we have an issue and we return false 
        lefties = ['(', '{', '[']
        matchy = {')':'(', '}':'{', ']': '[' }
        stack = [] 

        for i in range(len(s)): 
            if s[i] in lefties:
                stack.append(s[i]) 
            else: #if s in righties: 
                if not stack or stack[-1] != matchy[s[i]]: 
                    return False
                stack.pop()
            
                 
        return len(stack) == 0

            