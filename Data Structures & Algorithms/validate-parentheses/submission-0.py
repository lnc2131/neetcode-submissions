class Solution:
    def isValid(self, s: str) -> bool:
        def opposite(char1, char2):
            if (char1 == "{") and (char2 == "}"):
                return True 
            elif (char1 == "(") and (char2 == ")"):
                return True
            elif (char1 == "[") and (char2 == "]"):
                return True
            return False
        
   
        stack = []
        
        for i, char in enumerate(s): 
            stack.append(char)
            if len(stack) >= 2:
                if opposite(stack[-2], stack[-1]):
                    stack.pop()
                    stack.pop() 
        
        if len(stack) == 0:
            return True
        return False
        
            
            