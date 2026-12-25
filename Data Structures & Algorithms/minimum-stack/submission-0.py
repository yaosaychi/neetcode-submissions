class MinStack:

    def __init__(self):
        self.stack = []
        self.m_stack = []


    def push(self, val: int) -> None:
        if not self.m_stack:
            self.m_stack.append(val)
            self.stack.append(val)
        elif  self.m_stack[-1] > val:
            self.m_stack.append(val)
            self.stack.append(val)
        else:
            self.m_stack.append(self.m_stack[-1])
            self.stack.append(val)
        

    def pop(self) -> None:
        self.stack.pop()
        self.m_stack.pop()

    def top(self) -> int:
        item = self.stack[-1]
        return item
    def getMin(self) -> int:
        return self.m_stack[-1]
        
