class Solution:
    def isValid(self, s: str) -> bool:

        #we use a list as a stack pop one in there if it is the leftie ones, as soon as we see a rightie one, we pop if it matches the prev one in the stack if it does bueno we keep going, if it doesnt it means we have an issue and we return false 
        right = {')':'(', '}':'{', ']': '[' }
        stack = [] 

        for c in s: 
            if c not in right:
                stack.append(c)
                continue

            if not stack or stack[-1] != right[c]: 
                return False

            stack.pop()
            
                 
        return len(stack) == 0

            