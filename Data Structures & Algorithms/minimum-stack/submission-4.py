class MinStack:

    def __init__(self):
        self.stack = []
        self.top_val = None
        self.min_stack = []
        self.minTop = None

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.top_val = val
        if self.minTop is not None:
            if self.minTop >= val:
                self.minTop = val
                self.min_stack.append(val)
        else:
            self.minTop = val
            self.min_stack.append(val)
        

    def pop(self) -> None:
        if self.stack:
            popped_val = self.stack.pop()
            self.top_val = self.stack[-1] if self.stack else None
        if self.minTop is not None:
            if self.minTop == popped_val:
                self.min_stack.pop()
                self.minTop = self.min_stack[-1] if self.min_stack else None

    def top(self) -> int:
        return self.top_val

    def getMin(self) -> int:
        return self.minTop
        
