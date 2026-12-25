class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = list()
        ops = {"*", "/", "-", "+"}

        for token in tokens:
            
            if token in ops:
                top1 = stack.pop()
                top2 = stack.pop()

                if token == "*":
                    res = top1 * top2
                    stack.append(res)
                elif token == "-":
                    res = top2 - top1
                    stack.append(res)
                elif token == "+":
                    res = top1 + top2
                    stack.append(res)
                elif token == "/":
                    res = int(top2 / top1)
                    stack.append(res)
            else:
                stack.append(int(token))
        return stack[-1]
