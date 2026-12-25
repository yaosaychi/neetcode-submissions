class Solution:
    def isValid(self, s: str) -> bool:
        closed = {')':'(', ']':'[','}':'{'}

        stack = list()
    #[(])
        for char in s:
            if char in closed and stack:
                if stack[-1] == closed.get(char):
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return True if not stack else False