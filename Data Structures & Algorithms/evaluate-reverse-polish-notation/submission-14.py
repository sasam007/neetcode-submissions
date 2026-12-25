class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        intermediates = []

        for i,c in enumerate(tokens):
            n = 1
            if c not in {"+", "-", "*", "/"}:
                intermediates.append(int(c))
            else:
                if c == "+":
                    intermediates.append(intermediates.pop(-2) + intermediates.pop())
                elif c == "-":
                    intermediates.append(intermediates.pop(-2)- intermediates.pop())
                elif c == "*":
                    intermediates.append(intermediates.pop(-2) * intermediates.pop())
                elif c == "/":
                    intermediates.append(int(intermediates.pop(-2)/intermediates.pop()))
            
        return intermediates.pop()