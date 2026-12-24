class MinStack:

    def __init__(self):
        self.stack = []
        self.min_history = [] 

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.min_history) == 0 or val <= self.min_history[-1]:
            self.min_history.append(val)

    def pop(self) -> None:
        y = self.stack.pop()
        if y == self.min_history[-1]:
            self.min_history.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_history[-1]
        
